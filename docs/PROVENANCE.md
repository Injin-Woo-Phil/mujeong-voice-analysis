# Sources, contributors and changes

## Pinned edition

- Upstream repository: [ByungjunKim/Mujeong](https://github.com/ByungjunKim/Mujeong)
- Commit: [fc24d303dc14e8be738a9d4f4320f9a692153df9](https://github.com/ByungjunKim/Mujeong/tree/fc24d303dc14e8be738a9d4f4320f9a692153df9)
- Upstream XML path: `merged/무정_통합본_v3.xml`
- XML Git blob SHA: `5b3068c8db8673bbfcc4a4438d6c1f6c978ddb29`
- XML SHA-256: `c12771e311078cfd5b582cc83de833fd4f79da8ea0ea4abbec9f1721bc1d9b36`
- Data project: Korean Literary Texts and Network Analysis, a graduate course in the Department of Korean Language and Literature at Sungkyunkwan University, fall 2026
- Base text: Yi Gwangsu, *Mujeong* (1917), chapters 1–126 on Korean Wikisource
- Source license: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [upstream license text](../data/upstream/LICENSE-CC-BY-4.0.txt).

The analysis uses the pinned edition, so later upstream changes do not automatically alter its results. The [manifest](../data/upstream/original-manifest.json) lists the upstream path and blob hash of every pre-annotation TXT file. Local filenames give chapter ranges. The file contents are preserved byte for byte.

## Contributors credited in the source header

| Work | Contributor |
|---|---|
| TEI annotation and review, chapters 1–10 and 21–30 | Kim Gyeongmin (김경민) |
| TEI annotation and review, chapters 11–20 and 111–120 | Wang Seongun (왕성운) |
| TEI annotation and review, chapters 31–40 | Injin Woo (우인진) |
| TEI annotation and review, chapters 41–50 and 121–126 | Go Won (고원) |
| TEI annotation and review, chapters 51–60 | Seo Jaehyeon (서재현) |
| TEI annotation and review, chapters 61–70 | Won Seonmi (원선미) |
| TEI annotation and review, chapters 71–80 and 101–110 | Mok Soyeon (목소연) |
| TEI annotation and review, chapters 81–90 | Hong Hyeonyeong (홍현영) |
| TEI annotation and review, chapters 91–100 | Kim Gangeun (김강은) |
| Initial automated annotation | TEI Agent (DeepSeek API) |
| Merging chapter ranges and drafting common IDs | Byungjun Kim (김병준) |

The integrated XML and the excerpt retain the original `teiHeader`, which records these roles. The credits identify contributions to the source edition. Responsibility for the analysis code, documentation and interpretations in this repository is separate.

## Changes made for this analysis

1. Copied the complete XML and thirteen original TXT files without changing their contents.
2. Extracted chapters 15, 16, 24 and 31–40 from the XML and added a revision entry. Tests compare each selected chapter element with its source.
3. Extracted full-novel and chapter-level plain text. The [methods](METHODS.md) document note exclusion, whitespace normalization, and chapter and paragraph boundaries.
4. Generated CSV and JSON summaries and SVG charts from the existing annotations.
5. Selected passages by close reading in light of the research question and checked their locations and tag coverage against the edition.

The repository preserves the public scholarly credits in the source edition. Private wiki history, email, course submission records and PDFs of secondary scholarship are outside its scope.
