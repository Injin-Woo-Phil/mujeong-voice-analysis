"""Reproduce TEI-derived text, descriptive statistics and figures (Python 3.10+)."""
from __future__ import annotations
import argparse
import copy
import csv
import hashlib
import json
import re
from collections import Counter
from html import escape
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
NS = {'t': 'http://www.tei-c.org/ns/1.0'}
TEI = '{http://www.tei-c.org/ns/1.0}'
XML_ID = '{http://www.w3.org/XML/1998/namespace}id'
EXPECTED = 'c12771e311078cfd5b582cc83de833fd4f79da8ea0ea4abbec9f1721bc1d9b36'
COMMIT = 'fc24d303dc14e8be738a9d4f4320f9a692153df9'
CHARACTERS = {'#LHS': 'Hyeongsik', '#PYC': 'Yeongchae'}
SELECTED = {15, 16, 24, *range(31, 41)}

def mode(node):
    return {'true': 'speech', 'false': 'thought'}.get(node.get('aloud'), 'unknown')

def members(node):
    return set(node.get('who', '').split())

def nonspace(text):
    return sum(not c.isspace() for c in text)

def text_segments(node, owner=None):
    """Each character belongs to its innermost said; exclude editorial note text."""
    if node.tag == TEI + 'note':
        return
    if node.tag == TEI + 'said':
        owner = node
    if node.text:
        yield node.text, owner
    for child in node:
        yield from text_segments(child, owner)
        if child.tail:
            yield child.tail, owner

def plain(node):
    return ' '.join(''.join(s for s, _ in text_segments(node)).split())

def ratio(n, d):
    return round(n / d, 8) if d else None

def save_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

def save_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True)+'\n', encoding='utf-8')

def analyze(root):
    chapters = root.findall('.//t:div[@type="chapter"]', NS)
    events, paragraph_rows, chapter_rows = [], [], []
    for chapter in chapters:
        n = int(chapter.get('n'))
        ps = chapter.findall('.//t:p', NS)
        chapter_events = []
        chapter_chars = 0
        for pnum, p in enumerate(ps, 1):
            tags = p.findall('.//t:said', NS)
            parents = {child:parent for parent in p.iter() for child in parent}
            owned = Counter()
            segments = list(text_segments(p))
            pchars = sum(nonspace(s) for s, _ in segments)
            chapter_chars += pchars
            for text, owner in segments:
                if owner is not None:
                    owned[id(owner)] += nonspace(text)
            local = []
            for tagnum, t in enumerate(tags, 1):
                ancestor = parents.get(t)
                depth = 0
                while ancestor is not None:
                    depth += ancestor.tag == TEI+'said'
                    ancestor = parents.get(ancestor)
                row = dict(event_id=f'ch{n:03d}-p{pnum:03d}-s{tagnum:03d}', chapter=n, paragraph=pnum,
                           who=' '.join(sorted(members(t))), mode=mode(t), direct=t.get('direct','unknown'),
                           nesting_depth=depth, speaker_count=len(members(t)),
                           inclusive_chars=nonspace(plain(t)), exclusive_chars=owned[id(t)], text=plain(t))
                events.append(row); local.append(row); chapter_events.append(row)
            assert sum(r['exclusive_chars'] for r in local) <= pchars
            for who, name in CHARACTERS.items():
                mine = [r for r in local if who in r['who'].split()]
                c=Counter(r['mode'] for r in mine)
                paragraph_rows.append(dict(chapter=n,paragraph=pnum,who=who,name=name,paragraph_chars=pchars,
                                           speech=c['speech'],thought=c['thought'],unknown=c['unknown']))
        for who, name in CHARACTERS.items():
            mine = [r for r in chapter_events if who in r['who'].split()]
            c = Counter(r['mode'] for r in mine)
            coverage = sum(p['thought']>0 for p in paragraph_rows if p['chapter']==n and p['who']==who)
            d=dict(chapter=n,who=who,name=name,paragraphs=len(ps),chapter_chars=chapter_chars,
                   speech=c['speech'],thought=c['thought'],unknown=c['unknown'],thought_paragraphs=coverage,
                   thought_paragraph_fraction=ratio(coverage,len(ps)),
                   thought_tags_per_10000_chars=ratio(c['thought']*10000,chapter_chars))
            for m in ('speech','thought','unknown'):
                subset=[r for r in mine if r['mode']==m]
                d[m+'_solo_tags']=sum(r['speaker_count']==1 for r in subset)
                d[m+'_outermost_tags']=sum(r['nesting_depth']==0 for r in subset)
                d[m+'_exclusive_chars']=sum(r['exclusive_chars'] for r in subset)
                d[m+'_fractional_chars']=round(sum(r['exclusive_chars']/r['speaker_count'] for r in subset),6)
            d['direct_thought']=sum(r['mode']=='thought' and r['direct']=='true' for r in mine)
            d['indirect_thought']=sum(r['mode']=='thought' and r['direct']=='false' for r in mine)
            chapter_rows.append(d)
    return events, paragraph_rows, chapter_rows

def bar_svg(path, rows, title, field, unit):
    """Deterministic SVG chart. Zero baseline; exact data labels and explicit units."""
    groups=sorted(set(r['chapter'] for r in rows))
    maximum=max(float(r[field] or 0) for r in rows) or 1
    height=110+len(groups)*57
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {height}" role="img" aria-labelledby="title desc">',
         f'<title id="title">{escape(title)}</title><desc id="desc">{escape(unit)}. Blue bars show Hyeongsik and orange bars show Yeongchae. Bars start at zero.</desc>',
         '<rect width="100%" height="100%" fill="white"/>',
         '<g font-family="sans-serif" fill="#183239">',f'<text x="25" y="32" font-size="21">{escape(title)}</text>',
         f'<text x="25" y="58" font-size="13">{escape(unit)} · Blue: Hyeongsik / Orange: Yeongchae</text>']
    for i,n in enumerate(groups):
        y=85+i*57
        out.append(f'<text x="25" y="{y+20}" font-size="14">Ch. {n}</text>')
        for j,who in enumerate(CHARACTERS):
            r=next(r for r in rows if r['chapter']==n and r['who']==who)
            value=float(r[field] or 0); width=660*value/maximum
            label=str(int(value)) if value.is_integer() else f'{value:.2f}'
            out.append(f'<rect x="100" y="{y+j*21}" width="{width:.3f}" height="16" fill="{["#286787","#c65f20"][j]}"/>')
            out.append(f'<text x="{108+width:.3f}" y="{y+j*21+13}" font-size="13">{label}</text>')
    out.append('</g></svg>')
    path.write_text('\n'.join(out)+'\n',encoding='utf-8')

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=ROOT/'results')
    args=parser.parse_args(); out=args.output
    raw=(ROOT/'data/upstream/mujeong_v3.xml').read_bytes()
    if hashlib.sha256(raw).hexdigest()!=EXPECTED:
        raise ValueError('Pinned TEI v3 checksum mismatch')
    original=json.loads((ROOT/'data/upstream/original-manifest.json').read_text())
    for record in original:
        b=(ROOT/record['path']).read_bytes()
        blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
        if blob!=record['git_blob_sha']:
            raise ValueError('Original TXT differs: '+record['path'])
    root=ET.fromstring(raw)
    chapters=root.findall('.//t:div[@type="chapter"]',NS)
    assert [int(d.get('n')) for d in chapters]==list(range(1,127))
    events,paras,rows=analyze(root)
    assert len(events)==len(root.findall('.//t:said',NS))==1960
    totals={who:{m:sum(r[m] for r in rows if r['who']==who) for m in ('speech','thought','unknown')} for who in CHARACTERS}
    assert totals=={'#LHS':{'speech':384,'thought':193,'unknown':4},'#PYC':{'speech':159,'thought':67,'unknown':2}}
    save_csv(out/'events.csv',events)
    save_csv(out/'paragraphs.csv',paras)
    save_csv(out/'chapter-character.csv',rows)
    quality=dict(said_elements=len(events),mode_counts=dict(Counter(r['mode'] for r in events)),
                 nested_elements=sum(r['nesting_depth']>0 for r in events),ancestor_descendant_pairs=sum(r['nesting_depth'] for r in events),
                 multiple_speakers=sum(r['speaker_count']>1 for r in events),missing_who=sum(r['speaker_count']==0 for r in events),
                 direct_values=dict(Counter(r['direct'] for r in events)),
                 excluded_note_elements=len(root.findall('.//t:body//t:note',NS)))
    summary=dict(upstream_commit=COMMIT,xml_sha256=EXPECTED,chapters=126,paragraphs=len(paras)//2,
                 chapter_text_chars=sum(r['chapter_chars'] for r in rows if r['who']=='#PYC'),
                 character_totals=totals,quality=quality)
    save_json(out/'summary.json',summary)
    text_dir=out/'text'; text_dir.mkdir(parents=True,exist_ok=True)
    texts=[]
    for d in chapters:
        n=int(d.get('n')); body='\n\n'.join(plain(p) for p in d.findall('.//t:p',NS))+'\n'
        texts.append(f'제{n}장\n\n'+body)
        if n in SELECTED:
            (text_dir/f'chapter-{n:03d}.txt').write_text(body,encoding='utf-8')
    (text_dir/'mujeong-v3-extracted.txt').write_text('\n'.join(texts),encoding='utf-8')
    subset=copy.deepcopy(root)
    body=subset.find('.//t:body',NS)
    for child in list(body):
        if child.tag==TEI+'div' and int(child.get('n')) not in SELECTED:
            body.remove(child)
    # Retain attribution, encoding description and person registry; mark this derivative.
    revision=subset.find('t:teiHeader/t:revisionDesc',NS)
    if revision is None:
        revision=ET.SubElement(subset.find('t:teiHeader',NS),TEI+'revisionDesc')
    ET.SubElement(revision,TEI+'change',{'when':'2026-12-10'}).text='우인진 분석용 발췌: 15·16·24·31–40장만 보존. 태그와 본문은 재주석하지 않음. 원본은 fc24d303dc14e8be738a9d4f4320f9a692153df9 커밋.'
    ET.register_namespace('',NS['t'])
    ET.ElementTree(subset).write(out/'mujeong-v3-selected.xml',encoding='utf-8',xml_declaration=True)
    figs=out/'figures';figs.mkdir(exist_ok=True)
    region=[r for r in rows if 31<=r['chapter']<=40]
    bar_svg(figs/'thought-tags-31-40.svg',region,'Thought tags in chapters 31–40','thought','Number of said elements')
    bar_svg(figs/'thought-density-31-40.svg',region,'Thought tag density by chapter','thought_tags_per_10000_chars','Thought tags per 10,000 non-whitespace characters')
    focused=[r for r in rows if r['chapter'] in (15,16,24,35,36)]
    bar_svg(figs/'thought-characters.svg',focused,'Length of represented thought, counting nested text once','thought_fractional_chars','Non-whitespace characters, with joint attributions divided equally')
    # Corpus-level sensitivity summary: no inferential p-values for dependent tags.
    sensitivity=[]
    for who,name in CHARACTERS.items():
        for m in ('speech','thought'):
            mine=[r for r in events if who in r['who'].split() and r['mode']==m]
            sensitivity.append(dict(who=who,name=name,mode=m,all_tags=len(mine),solo_tags=sum(r['speaker_count']==1 for r in mine),
                                    outermost_tags=sum(r['nesting_depth']==0 for r in mine),
                                    fractional_exclusive_chars=round(sum(r['exclusive_chars']/r['speaker_count'] for r in mine),6)))
    save_csv(out/'sensitivity.csv',sensitivity)
    print(json.dumps(summary,ensure_ascii=False,indent=2))

if __name__=='__main__':
    main()
