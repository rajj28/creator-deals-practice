# Pull requests to review

Each one is a branch. Read the description, read the changes, then run the code before you decide.

Switch to a branch and see what it changes:

```bash
git switch pr/1-top-creators
git diff main...HEAD
```

Go back with `git switch main`.

Write your review as if the author will read it. For each problem, say what's wrong, why it matters and what you'd do instead. Put the biggest risk first, and finish with "approve" or "request changes".

## 1. Add top creators by niche

Branch: `pr/1-top-creators`

> Brands keep asking who the top creators are in a niche. This adds `GET /creators/top?niche=food`, which ranks creators by how much they've been paid.

## 2. Let brands cancel a deal

Branch: `pr/2-cancel-deal`

> Adds `POST /deals/{deal_id}/cancel`, which sets a deal's status to cancelled. Includes a test.

## 3. Score creators against a brief with AI

Branch: `pr/3-ai-match`

> Adds `POST /match`. The AI model gives each creator a score from 0 to 100 for a brand's brief, and the best matches come first. Scores are cached so we don't pay for the same call twice.
