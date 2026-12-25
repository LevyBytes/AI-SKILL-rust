# HIR type checking, coercions and method lookup

- Open when finding which crate converts `hir::Ty` to `Ty<'tcx>` and which one checks function bodies. [HIR type checking: collection in `hir_analysis` and bodies in `hir_typeck`](type-collection-and-body-checking.md).
- Open when an expression is implicitly converted to a known target type through `FnCtxt::coerce`. [Coercions: sites, one-to-one coercions and adjustments](coercion-sites-and-adjustments.md).
- Open when the arms of a `match` have different types that must meet in one, or `CoerceMany` has to be called. [LUB coercions: finding a common target type step by step](lub-coercions.md).
- Open when reading or changing the code that computes a mutual supertype of the current type and a new one. [LUB coercion implementation: `CoerceMany`, `try_find_coercion_lub` and `use_lub`](lub-coercion-implementation.md).
- Open when an expression is coerced a second time by a later step, or a deref and an unsizing coercion cannot be combined. [Transitive coercions in `CoerceMany`](transitive-coercions.md).
- Open when calling a coercion function inside `probe` or `commit_if_ok`, or a coercion leaves unwanted inference effects. [Coercion pitfalls: probes, never-to-any, subtyping fallback and extra constraints](coercion-pitfalls.md).
- Open when a `receiver.method()` call picks an unexpected method through autoderef, autoref or a trait candidate. [Method lookup: probing and confirmation](method-lookup.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
