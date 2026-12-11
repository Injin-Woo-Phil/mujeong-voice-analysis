# Speech and thought in *Mujeong*

**Why does Yeongchae break off her account of her past when she speaks to Hyeongsik?** This project uses a collaboratively annotated TEI edition of Yi Gwangsu’s novel *Mujeong* (무정) to count passages of audible speech and represented thought, then compares how chapters 15, 16, 24 and 35 explain the same encounter. Analysis by Injin Woo.

## Authorship and AI assistance

I used ChatGPT 6.2 Astra to build this repository through natural-language coding instructions. I directed the coding, reviewed the work and checked the figures and results. ChatGPT drafted the documentation that follows this disclosure and assisted with the analysis of the annotated material. The TEI annotations come from a course team project. I tagged and reviewed chapters 31–40 and obtained permission to copy and adapt material from the shared project.

This independent repository draws on [ByungjunKim/Mujeong](https://github.com/ByungjunKim/Mujeong). I selected the integrated v3 XML and the pre-annotation text files needed to calculate shares across the novel. The upstream project also contains graphs, RAG and agent data outside the scope of this analysis.

## Reading the analysis

- [Results](docs/RESULTS.md) compares the measures and explains what they establish about the encounter.
- [Methods](docs/METHODS.md) defines the units, denominators and rules for nested and jointly attributed passages.
- [Passage comparison](docs/PASSAGES.md) traces the prospect of rejection and the limits of financial help across chapters 16, 24 and 35.
- [Provenance](docs/PROVENANCE.md) identifies the edition, contributors, license and changes.

![Distribution of thought tags in chapters 31–40](results/figures/thought-tags-31-40.svg)

## Findings

| Measure | Hyeongsik | Yeongchae |
|---|---:|---:|
| Audible speech tags across the novel | 384 | 159 |
| Share of the two characters’ combined audible tags | 70.7% | 29.3% |
| Thought tags across the novel | 193 | 67 |
| Chapter 16 thought tags / attributed characters of text | 34 / 1,105 | 0 / 0 |
| Chapter 35 thought tags / attributed characters of text | 0 / 0 | 15 / 1,199 |

Text lengths exclude whitespace and count nested text once. Jointly attributed text is divided equally among speakers. All thought tags in chapters 16 and 35 have a single attribution. Tag count, passage length and quality of deliberation measure different things. In chapter 24, part of a character’s reasoning falls outside the `said` tags.

## Reproducing the results

From the repository root, run the following commands with Python 3.10 or later. The scripts use the standard library.

```bash
python3 scripts/analyze.py
python3 -m unittest discover -s tests -v
```

The first command checks the edition checksum and the original text files’ Git blob hashes, then regenerates `results/`. The tests rerun the analysis in a temporary directory and check nested quotations, exact speaker IDs, unclassified tags, joint attribution, reproducibility and the integrity of the selected XML chapters.

## Files

| Path | Contents |
|---|---|
| `data/upstream/mujeong_v3.xml` | Integrated TEI v3, chapters 1–126, as supplied at the pinned commit |
| `data/original/` | Thirteen pre-annotation plain-text files, with original bytes preserved |
| `data/upstream/original-manifest.json` | Original filenames, source URLs and Git blob hashes |
| `results/mujeong-v3-selected.xml` | Chapters 15, 16, 24 and 31–40, with the original header and person registry |
| `results/text/` | Full text and selected chapter files extracted from v3 |
| `results/chapter-character.csv` | Tag counts, text lengths, paragraph coverage and adjusted measures for both characters in all 126 chapters |
| `results/paragraphs.csv` | Speech and thought counts for both characters in every paragraph |
| `results/events.csv` | Location, attributes, text, length and nesting depth for all 1,960 `said` elements |
| `results/sensitivity.csv` | Novel-wide counts under alternative rules for joint attribution and nesting |
| `results/summary.json` | Totals and quality checks, including unclassified and nested tags |
| `results/figures/` | Three SVG charts with values and units |
| `scripts/analyze.py`, `tests/test_analysis.py` | Analysis and reproduction tests |

## Interpretation and attribution

The figures describe editorial annotations in this edition. Tags within a chapter depend on one another, so the analysis reports descriptive statistics. In chapter 35 Yeongchae considers several possible consequences of speaking. This gives grounds to question a reading of her silence as unreflective. Her other decisions and the novel’s broader gender structure require separate arguments.

The team supplied the TEI annotations. Injin Woo used ChatGPT/Codex for the analysis code and project documentation. Automated checks verify hashes, totals, text lengths and passage locations. The literary interpretation rests on close reading.

The upstream data carry a CC BY 4.0 license. This repository retains the original attribution. Responsibility for the interpretation belongs to the author of this analysis. See [license and reuse terms](LICENSE.md).
