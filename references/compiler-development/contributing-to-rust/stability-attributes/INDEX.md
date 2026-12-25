# Stability attributes

- Open when a new library item needs its feature name, tracking issue or version. [Stability attributes: `unstable`, `stable` and `staged_api`](unstable-stable-and-staged-api.md).
- Open when a `const fn` or intrinsic in the library is rejected by recursive const stability checks. [Const stability: `rustc_const_unstable`, `rustc_const_stable`, `rustc_const_stable_indirect` and exceptions](const-stability-attributes.md).
- Open when a trait method's default implementation should stay unstable while the trait can be implemented on stable. [`rustc_default_body_unstable`](rustc-default-body-unstable.md).
- Open when the libs team accepted an API and `#[unstable]` must become `#[stable]` with `CURRENT_RUSTC_VERSION`. [Stabilizing a library feature](stabilizing-a-library-feature.md).
- Open when a stable library macro expands to code that uses an unstable feature. [`allow_internal_unstable` for macros and desugarings](allow-internal-unstable.md).
- Open when retiring a library item with `since`, `note` and a machine-applicable `suggestion`. [`deprecated` in the standard library](deprecated.md).
- Open when an `impl` of a stable trait for a stable type should itself be unstable. [`unstable_feature_bound` for impls, functions and traits](unstable-feature-bound.md).
- Open when users of an old feature name should get a helpful error through `old_name` or `unstable_removed`. [Renamed and removed library features](renamed-and-removed-features.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
