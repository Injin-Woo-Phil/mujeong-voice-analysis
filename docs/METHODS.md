# Methods

## Edition and scope

The analysis covers the integrated v3 edition at commit `fc24d303dc14e8be738a9d4f4320f9a692153df9`: 126 chapters, 1,961 paragraphs and 1,960 `said` elements. Chapters 15, 16, 24 and 35 were selected because they return to the same meeting and the moment Yeongchae breaks off her account. Chapters 31–40 retain the scope of the earlier tagging assignment and presentation. This selection supports a comparison of particular passages. It provides no random sample from which to generalize across the novel.

## Measures

| Measure | Definition | Unit or counting rule |
|---|---|---|
| Tag count | Number of `said` elements whose space-separated `who` list contains the character’s ID | One per element, including each nested element |
| Speech / thought | `aloud=true` / `aloud=false` | Missing or other values are `unknown` |
| Direct / indirect thought | `direct=true` / `direct=false` on a thought tag | Uses the source attribute |
| Paragraph coverage | Paragraphs with at least one thought tag for the character, divided by all paragraphs in the chapter | Fraction from 0 to 1 |
| Chapter length | Non-whitespace Unicode characters in the chapter’s paragraph text | Includes punctuation and digits and excludes note contents |
| Tag density | Thought tags × 10,000 / chapter length | Tags per 10,000 non-whitespace characters |
| `inclusive_chars` | Text length within a tag, including nested text | Recorded per tag and excluded from aggregate length calculations |
| `exclusive_chars` | Each piece of text belongs to its innermost `said` | Counted once |
| `fractional_chars` | Exclusive characters divided by the number of distinct `who` IDs | Equal shares for joint attribution |
| `solo_tags` | Tags with exactly one character in `who` | Excludes joint tags |
| `outermost_tags` | Tags outside any other `said` element | Excludes inner tags |

Speaker IDs require an exact match. For example, `#PYC_OTHER` and `#PYC` identify different speakers. Each participant receives one tag for jointly attributed speech, so summing character totals can count a single element more than once. Hyeongsik and Yeongchae share no audible tag in this edition, which makes their combined total of 543 free of duplication.

If the innermost tag is unclassified, its text stays unclassified. Text outside any tag receives no automatic character attribution. Dividing joint text equally avoids double counting. The division is a convention rather than an observation of how much each speaker said. The analysis also reports counts for individually attributed tags.

## Text extraction

`data/original/` contains the upstream pre-annotation TXT files. Local filenames indicate chapter ranges. Git blob hashes verify that the contents and line endings match the originals, including differences in formatting and chapter divisions across contributors.

`results/text/` contains plain text derived from the v3 XML. The script traverses each paragraph once, collapses consecutive whitespace to one space and inserts a blank line between paragraphs. The full text includes chapter headings. Extraction and length calculations omit the contents of two `note` elements and retain the text immediately following them. Tag boundaries introduce no extra spaces. The extracted files and the pre-annotation files are distinct editions. A character-by-character collation remains outside the project’s scope.

The XML excerpt copies the selected chapter elements, preserves the contributor information and person registry, and adds a revision entry. Serialization can change while chapter text and tag attributes are preserved. The tests check chapter preservation. Full TEI schema validation was outside their scope.

## Descriptive statistics and sensitivity analysis

The counts cover a complete edition. Tags share paragraphs, chapters and annotators, and their boundaries reflect editorial judgment. A chi-squared test treating each tag as an independent observation would give a misleading impression of precision. For these reasons the analysis reports neither sampling confidence intervals nor p-values.

The comparisons cover raw and chapter-length-adjusted counts, inclusion or exclusion of joint tags, inclusion or exclusion of nested tags, tag counts versus text lengths with duplication removed, and paragraph coverage. Paragraphs vary in length, so their coverage measures how widely tags are distributed across paragraphs. The literary significance of each contrast is argued through close reading.

## Limits

Some passages representing thought fall outside tags, including the financial reasoning in chapter 24, paragraph 1. Text length reveals how much tag sizes vary but still misses untagged thought. Hyeongsik’s seven thought tags in chapter 24 cover only 19 characters of text. Short phrases were tagged within a longer passage of reflection. The figure alone gives little grounds for concluding that he barely thinks in this chapter.
