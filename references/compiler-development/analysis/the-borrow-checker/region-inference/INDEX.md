# Region inference (NLL)

- Open when following `replace_regions_in_mir` and `compute_regions` from collected constraints to final values. [Region inference (NLL): stages, constraints and the propagation idea](overview.md).
- Open when looking up which struct field holds outlives constraints, liveness or the points a lifetime contains. [Region variables, `RegionElement` values and `RegionInferenceContext`](region-values-and-inference-context.md).
- Open when wanting a worked run from liveness and outlives constraints to the reported error. [Region inference example: returning `&'a usize` as `&'b usize`](example-two-unrelated-lifetimes.md).
- Open when liveness and outlives constraints are solved to a fixed point over region values. [Constraint propagation](constraint-propagation/INDEX.md).
- Open when named lifetimes of a function are set up, given values and checked against its bounds. [Universal regions: lifetime parameters and `'static`](universal-regions/INDEX.md).
- Open when a region from `impl Trait` must equal one of several choice regions. [Member constraints](member-constraints/INDEX.md).
- Open when higher ranked `for<'a>` types are compared and unknown regions such as `!1` take part in inference. [Placeholders and universes](placeholders-and-universes/INDEX.md).
- Open when borrow checking a closure body meets an outlives requirement it cannot prove by itself. [Propagating closure constraints to the creating function](propagating-closure-constraints.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
