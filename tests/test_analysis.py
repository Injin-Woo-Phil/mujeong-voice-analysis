import importlib.util
from pathlib import Path
import tempfile
import subprocess
import sys
import unittest
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('analysis',ROOT/'scripts/analyze.py')
a=importlib.util.module_from_spec(spec); spec.loader.exec_module(a)

class AnalysisTests(unittest.TestCase):
    def test_nested_quotes_have_one_character_owner(self):
        p=ET.fromstring('<p xmlns="http://www.tei-c.org/ns/1.0">N<said who="#LHS" aloud="false">AB<said who="#PYC" aloud="true">CD</said>EF</said>G<note>IGNORE</note>H</p>')
        pieces=list(a.text_segments(p))
        self.assertEqual(a.plain(p),'NABCDEFGH')
        lhs=sum(a.nonspace(s) for s,t in pieces if t is not None and '#LHS' in a.members(t))
        pyc=sum(a.nonspace(s) for s,t in pieces if t is not None and '#PYC' in a.members(t))
        self.assertEqual((lhs,pyc),(4,2))
        self.assertEqual(a.nonspace(a.plain(p)),9)

    def test_exact_identifier_and_unknown(self):
        t=ET.fromstring('<said who="#PYC_OTHER #LHS #PYC"/>')
        self.assertIn('#PYC',a.members(t))
        self.assertEqual(a.mode(t),'unknown')
        t.set('who','#PYC_OTHER')
        self.assertNotIn('#PYC',a.members(t))
        self.assertIsNone(a.ratio(0,0))

    def test_joint_attribution_fraction(self):
        root=ET.fromstring('<TEI xmlns="http://www.tei-c.org/ns/1.0"><text><body><div type="chapter" n="1"><p><said who="#LHS #PYC" aloud="true">ABCD</said></p></div></body></text></TEI>')
        events,paras,rows=a.analyze(root)
        self.assertEqual(len(events),1)
        self.assertEqual([r['speech'] for r in rows],[1,1])
        self.assertEqual([r['speech_fractional_chars'] for r in rows],[2,2])
        self.assertEqual([r['speech_solo_tags'] for r in rows],[0,0])

    def test_reproduction_and_selected_text(self):
        with tempfile.TemporaryDirectory() as d:
            output=Path(d)/'results'
            subprocess.run([sys.executable,str(ROOT/'scripts/analyze.py'),'--output',str(output)],check=True,stdout=subprocess.DEVNULL)
            expected=list((ROOT/'results').rglob('*'))
            for p in expected:
                if p.is_file():
                    self.assertEqual(p.read_bytes(),(output/p.relative_to(ROOT/'results')).read_bytes(),str(p))
            selected=ET.parse(output/'mujeong-v3-selected.xml')
            full=ET.parse(ROOT/'data/upstream/mujeong_v3.xml')
            ds=selected.findall('.//t:div[@type="chapter"]',a.NS)
            self.assertEqual({int(d.get('n')) for d in ds},a.SELECTED)
            for chapter in ds:
                original=full.find(f'.//t:div[@type="chapter"][@n="{chapter.get("n")}"]',a.NS)
                self.assertEqual(ET.tostring(chapter),ET.tostring(original))

if __name__=='__main__':
    unittest.main()
