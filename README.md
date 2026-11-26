# RecoValidator — Recommendation Systems Ranking Evaluation

A proposed offline evaluation workflow for comparing recommendation algorithms under a consistent candidate-selection and ranking protocol. It is intended for ML engineers who need to determine whether a model improves personalized recommendations beyond a popularity baseline.

The main scenario is to evaluate ranked item lists against later user interactions while keeping the eligible item catalog, cutoff, and filtering rules comparable across models.

**Status: Concept — implementation is not included in this repository.** No recommender, interaction dataset, metric engine, or evaluation results are provided.

## Proposed Workflow

1. Supply timestamped user–item interactions and catalog availability information. Define which interactions count as relevance and how repeated events are handled.
2. Build chronological development and evaluation periods. Construct user histories using only interactions available before each recommendation timestamp.
3. Generate eligible candidates for each user, excluding unavailable items and previously consumed items when appropriate for the product.
4. Compare a popularity baseline and candidate algorithms. For ranker-only comparisons, use the same candidate sets; assess candidate retrieval coverage separately.
5. Aggregate ranking metrics by user and report cohort sizes, exclusions, catalog coverage, and recommendation concentration.

## Proposed Design

A compact evaluator would separate interaction preparation, candidate eligibility, recommendation adapters, and metrics. Every adapter would return ordered, unique item IDs associated with a user and recommendation timestamp.

Proposed primary metrics are Recall@k for held-out relevance coverage and nDCG@k for ranking position. MRR would be included when finding the first relevant item matches the intended product behavior. Reporting rules would specify the cutoff, relevance definition, averaging method, and treatment of users without evaluable positives.

Full-catalog and sampled-candidate evaluations would be labeled separately. Models evaluated against different negative samples would not be presented as directly comparable.

## Illustrative Example

Suppose a user's later relevant items are `{B, E}`. Two hypothetical recommendation lists are:

```text
Model A: B, C, E
Model B: C, D, B
```

Model A places more of the held-out relevant items in the list and ranks a relevant item first. This constructed example illustrates the distinction between coverage and order; it is not a model result.

## Scope & Limitations

The concept covers offline ranking evaluation, not serving or online experimentation. Unobserved interactions are not necessarily dislikes, and logged behavior reflects previous exposure policies. Cold-start users and items require explicit handling. Improved offline ranking metrics would not, by themselves, demonstrate increased engagement or business value.
