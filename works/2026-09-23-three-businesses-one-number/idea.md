# Three businesses. One number.

## Key concept

Net Promoter Score is a subtraction. Ask "how likely are you to recommend us, 0 to 10", call 9s
and 10s promoters, call 0s through 6s detractors, and report the percentage of the first minus the
percentage of the second. Every 7 and every 8 is thrown away before the arithmetic starts.

Two consequences follow, and neither of them survives being written down as well as it survives
being drawn.

**The score has no inverse.** Because it is a difference of two shares, a very large family of
populations maps onto one number. Three of them are on this sheet, a hundred people each:

| | promoters (9-10) | passives (7-8), deleted | detractors (0-6) | NPS |
|---|---|---|---|---|
| A | 40 | 60 | 0 | +40 |
| B | 60 | 20 | 20 | +40 |
| C | 55 | 30 | 15 | +40 |

Column A is a business nobody actively dislikes and almost nobody loves - sixty of its hundred
answers are deleted on the way to the score. Column B is polarised: three in five love it, one in
five want out. Column C is ordinary. They are not the same company in any respect that matters,
and the board sees the same +40 from all three.

**The number is noisier than the move being reported.** The variance of a difference of two
proportions is `[p + d - (p - d)^2] / n`. For column C at n = 100 that is a standard deviation of
7.35 NPS points, so the 95 per cent band on the +40 runs from about +26 to +54. A three-point
quarterly improvement is not an improvement. It is the sample.

## Explanation

**Why isotype, and why the passives are hollow.** The whole claim is a claim about counting, so
the grammar has to be one where counting is the only thing that happens. ISOTYPE's rule - more
people means more figures, never a bigger figure - means the three columns cannot lie about their
shape, and the reader does the comparison with their eyes before reading a single label. Every one
of the 300 figures is drawn; none is symbolised or summarised.

The design decision that carries the argument is what happens to the 7s and 8s. They are not
removed from the picture, because they were not removed from the survey - they answered, they are
in the denominator of the population, and the metric simply refuses to count them. So they are
drawn as unfilled hairline figures: present, countable, visibly outside the sum. They are
deliberately **not** struck through. A cross reads as "this answer is wrong", and these answers are
not wrong. They are discarded, which is a different and more interesting accusation.

**Why the stamp is identical three times.** The punchline is sameness, so the three +40s are set at
the same size, same weight, same position under their column. Any variation - a colour, a scale, an
emphasis on the "interesting" one - would soften the exact thing the piece is for.

**What the piece does not claim.** It does not say NPS is worthless. It says the score alone is not
invertible and not stable at survey-sized n. The fix is cheap and is in the takeaway: publish the
three shares and the n beside the score, and stop reading quarter-to-quarter moves that sit inside
the band.

## The lesson worth stealing

**Draw the discard, not just the result.** When a metric deletes part of its own input, the
argument lives in the deleted part. Keep it on the page in a demoted register - present, countable,
visibly not counted - instead of drawing only what the metric kept. Most metric critiques draw the
output and label it wrong; this one draws the input and lets the reader watch it disappear.

## Recipe

DESIGN-BUILT, not prompted. `build.py` writes `poster.html`; headless Chrome renders it at
1000x1250 CSS px with `--force-device-scale-factor=2`, giving 2000x2500 at 4:5.

- **Style:** SV-048 Handmade Census, first outing, re-routed from hybrid to design-build. Each unit
  stays a hand-drawn figure, but the hand is a seeded wobble in the SVG path rather than a
  generated raster, so the count is exact and the type cannot garble.
- **Marks:** one figure = one respondent. 300 figures, all drawn. Figure size constant at 16x21 px
  everywhere and carrying no meaning. The 27x38 px cell is taller than it is wide - that is
  whitespace, not scale.
- **Colour:** deep teal `#1F6F6B` = a 9 or a 10. Oxblood `#9C3B2E` = a 0 to a 6. Those two hues
  appear nowhere else. Passives are hairline `#C9C0B4` outlines. Everything structural is warm
  grey and means nothing.
- **Type:** Fraunces for the title, the three stamps and the takeaway; Inter for labels; IBM Plex
  Mono for every count and the source line.
- **Assertions before the file is written:** each column sums to 100; all three scores equal +40;
  the standard deviation and the 95 per cent band are recomputed from this sheet's own column C
  rather than copied from the source; the three column widths plus two gaps equal the content
  width exactly.

## Sources

- Buckets, the deleted 7s and 8s, the worked distributions and the variance expression: Phoebe's
  Wednesday Data Decode KPI repo, NPS entry, decoded and posted 2026-09-09 jointly with CSAT.
- Origin of the metric: Frederick F. Reichheld, "The One Number You Need to Grow", *Harvard
  Business Review*, December 2003.
- The peer-reviewed challenge: Keiningham, Cooil, Andreassen & Aksoy, "A Longitudinal Examination
  of Net Promoter and Firm Revenue Growth", *Journal of Marketing* 71(3), 2007, 39-51 - 21 firms,
  15,500+ interviews, NPS statistically indistinguishable from ACSI as a growth predictor.
- Relationship NPS and transactional NPS are both called NPS and are not comparable.
