# You funded the penthouse. Nobody plumbed the building.

## Key concept

Most AI budgets pay for the model and assume the building around it already exists. It usually
does not. The model is a small room at the top of a tall system: getting data in, cleaning it,
reshaping it, watching it once it is live. When those floors are not built, the model still looks
finished on launch night. It runs because a person is carrying the data up the stairs by hand.

## Explanation

The picture is a paper apartment building cut open like a doll's house.

- **The penthouse is small on purpose.** It holds THE MODEL, the chandelier and the people cutting
  the ribbon. In 2015, Google engineers drew a real ML system the same way: the ML code as a small
  black box in the middle, and the infrastructure around it "vast and complex" (Sculley et al.,
  *Hidden Technical Debt in Machine Learning Systems*, NIPS 2015, Figure 1).
- **The four floors below are bare.** INGEST, CLEAN, TRANSFORM, MONITOR. Pipes come in from the
  side and stop short. That is the pipeline nobody funded.
- **The data engineer on the stairs is the plumbing.** Two buckets from the RAW DATA tank in the
  basement, every day, so the penthouse tap keeps dripping. In RAND's interviews with 65
  experienced data scientists and engineers, one called data engineers "the plumbers of data
  science" - and the report notes their work is often looked down on as menial.
- **Blue means data moving.** It appears only in the tank, the buckets, the spilled drops and the
  penthouse tap. Everywhere else the building is dry.

## The evidence

RAND's 2024 report *The Root Causes of Failure for Artificial Intelligence Projects and How They
Can Succeed* (Ryseff, De Bruhl and Newberry) starts from a figure it attributes to outside
estimates: more than 80 percent of AI projects fail, about twice the rate of IT projects that do
not involve AI. Its own contribution is the why. Of the five leading root causes it found, two are
on the floors in this picture:

- the organisation lacks the data needed to train an effective model;
- the organisation lacks the infrastructure to manage its data and deploy finished models.

Its recommendation for leaders is direct: invest up front in infrastructure for data governance
and model deployment.

The 80 percent figure is RAND citing other estimates, not a RAND measurement, which is why the
plaque in the picture says "by some estimates". The building's proportions are a drawing, not a
statistic.

## What to change

1. **Price the floors, not just the penthouse.** A model line item without ingest, cleaning and
   monitoring line items is a partial budget.
2. **Count the buckets.** Ask who moves the data by hand today, and how many hours a week. That
   number is the pipeline you have not paid for yet.
3. **Fund the plumbers before the opening.** The ribbon-cutting is the cheapest moment to build
   the floors and the most expensive moment to discover they are missing.

## Sources

- D. Sculley, G. Holt, D. Golovin et al., "Hidden Technical Debt in Machine Learning Systems",
  Advances in Neural Information Processing Systems 28 (NIPS 2015), Figure 1 -
  https://papers.nips.cc/paper_files/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html
- J. Ryseff, B. F. De Bruhl, S. J. Newberry, *The Root Causes of Failure for Artificial Intelligence
  Projects and How They Can Succeed*, RAND RR-A2680-1, 2024 -
  https://www.rand.org/pubs/research_reports/RRA2680-1.html

## Recipe

- **Maker:** raster, GPT Image via codex-cli (baoyu-image-gen), 2:3, two variants; every word on the
  image checked letter by letter at full resolution.
- **Register:** cut-paper diorama x encyclopedia cutaway - first use on the wall.
- **Look:** layered coloured card photographed on white; gold only in the penthouse, blue only
  where data moves.
- **Prompt:** see `meta.yml`.
