# Results and interpretation

I used ChatGPT 6.2 Astra to build the repository and write the code. The findings below combine counts from the annotated edition with a close reading of the passages.

## Speech across the novel

Of the novel’s 1,960 `said` elements, 1,546 represent audible speech, 383 represent thought and 31 are unclassified. Hyeongsik accounts for 384 audible tags (24.8%) and Yeongchae for 159 (10.3%). The remaining 1,003 (64.9%) belong to neither character. Of the two characters’ combined 543 audible tags, Hyeongsik accounts for 70.7% and Yeongchae for 29.3%. This denominator includes their speech to other people as well as to one another.

## Chapters that revisit the encounter

| Chapter and character | Chapter length (characters) | Thought tags | Paragraphs containing thought | Thought tags per 10,000 characters | Characters of attributed thought |
|---|---:|---:|---:|---:|---:|
| 15 · Hyeongsik | 2,034 | 1 | 1/8 (12.5%) | 4.92 | 55 |
| 15 · Yeongchae | 2,034 | 3 | 1/8 (12.5%) | 14.75 | 373 |
| 16 · Hyeongsik | 2,003 | 34 | 1/4 (25.0%) | 169.75 | 1,105 |
| 24 · Hyeongsik | 1,983 | 7 | 2/2 (100.0%) | 35.30 | 19 |
| 35 · Yeongchae | 1,985 | 15 | 6/7 (85.7%) | 75.57 | 1,199 |
| 36 · Hyeongsik | 2,053 | 10 | 3/7 (42.9%) | 48.71 | 273 |

Text lengths exclude whitespace and assign nested text only once. The [methods](METHODS.md) define each measure. The [complete CSV](../results/chapter-character.csv) includes zero values for character–chapter combinations omitted here.

Chapters 16 and 35 are similar in length, yet the two measures reverse the ranking. Hyeongsik’s 34 thought tags in chapter 16 cover 1,105 characters. Yeongchae’s 15 in chapter 35 cover 1,199. Fewer tags can therefore encompass a longer stretch of represented thought. Length alone tells us little about the depth or soundness of a character’s reasoning.

![Text attributed to each character’s thought, counting nested text once](../results/figures/thought-characters.svg)

## Yeongchae’s thought in chapter 35

Chapter 35 contains 15 of Yeongchae’s 67 thought tags across the novel (22.4%). The counts by paragraph are 3, 3, 1, 5, 1, 2 and 0. Eleven tags represent thought directly and four indirectly. The opening paragraph, which looks back on her decision to stop speaking, contains three indirect thought tags. The 15 tags across the chapter cannot all be counted as reasons for that decision.

Within chapters 31–40, the concentration of Yeongchae’s thought in chapter 35 remains visible after adjustment for chapter length. Hyeongsik has ten thought tags in the following chapter. The shift describes a local pattern. Establishing focalization across entire chapters or the narrative structure of installments 36–85 would require further evidence.

![Thought tags per 10,000 characters of chapter text](../results/figures/thought-density-31-40.svg)

## Sensitivity to counting rules

| Character and mode | All tags | Single attribution only | Outermost tags only | Text length after dividing joint attributions |
|---|---:|---:|---:|---:|
| Hyeongsik · speech | 384 | 384 | 383 | 7,976.00 |
| Yeongchae · speech | 159 | 156 | 158 | 5,695.00 |
| Hyeongsik · thought | 193 | 191 | 192 | 7,006.83 |
| Yeongchae · thought | 67 | 63 | 65 | 2,959.33 |

Hyeongsik retains the larger share of audible tags when the comparison is restricted to single attributions or to outermost tags. Comparing text lengths gives a different proportion. The appropriate measure depends on whether the question concerns the number of annotated units or the amount of text they cover.

## Why Yeongchae stops speaking

In chapter 35, Yeongchae considers whether Hyeongsik would reject her on learning her status as a *gisaeng*. She also considers what would happen if he accepted her: he lacks the means to help her, and the request itself could cause him distress. In chapters 16 and 24, Hyeongsik has already guessed at some of these reasons. Chapter 35 allows the reader to compare those guesses with judgments the narrative attributes to Yeongchae herself.

These passages give reason to question a reading of this particular silence as an unreflective act. The argument does not settle how to interpret her earlier decision to become a *gisaeng* or the novel’s broader emphasis on Hyeongsik. Counts locate passages worth examining and reveal the limits of the annotations. The evidence for deliberation comes from the [passage comparison](PASSAGES.md).
