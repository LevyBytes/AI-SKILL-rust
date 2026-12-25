# Stability in code: adding an unstable feature step by step

The below steps needs to be followed in order to implement a new unstable feature:

1. Open or identify the [tracking issue](gates-tracking-issues-and-experiments.md#tracking-issues).
   For features that are part of an accept RFC or approved lang experiment,
   use the tracking issue for that.

   Label the tracking issue with `C-tracking-issue` and the relevant `F-feature_name` label
   (adding that label if needed).

1. Pick a name for the feature gate (for RFCs, use the name in the RFC).

1. Add the feature name to `rustc_span/src/symbol.rs` in the `Symbols {...}` block.

   Note that this block must be in alphabetical order.

1. Add a feature gate declaration to `rustc_feature/src/unstable.rs`
   in the unstable `declare_features` block.

   ```rust ignore
   /// description of feature
   (unstable, $feature_name, "CURRENT_RUSTC_VERSION", Some($tracking_issue_number))
   ```

   If you haven't yet opened a tracking issue
   (e.g. because you want initial feedback on whether the feature is likely to be accepted),
   you can temporarily use `None` - but make sure to update it before the PR is merged!

   For example:

   ```rust ignore
   /// Allows defining identifiers beyond ASCII.
   (unstable, non_ascii_idents, "CURRENT_RUSTC_VERSION", Some(55467)),
   ```

   Features can be marked as incomplete,
   and trigger the warn-by-default [`incomplete_features` lint](../../../compiler/lint-list/attributes-and-macros/incomplete-features-lint.md)
   by setting their type to `incomplete`:


   ```rust ignore
   /// Allows deref patterns.
   (incomplete, deref_patterns, "CURRENT_RUSTC_VERSION", Some(87121)),
   ```

   Feature flags related to a lang experiment must be marked as `incomplete`
   until an RFC is accepted for the feature.

   To avoid [semantic merge conflicts](https://bors.tech/essay/2017/02/02/pitch/),
   use `CURRENT_RUSTC_VERSION` instead of `1.70` or another explicit version number.


1. Prevent usage of the new feature unless the feature gate is set.
   You can check it in most places in the compiler
   using the expression `tcx.features().$feature_name()`.

    If the feature gate is not set,
    you should either maintain the pre-feature behavior or raise an error,
    depending on what makes sense.
    Errors should generally use [`rustc_session::errors::feature_err`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_session/errors/fn.feature_err.html).
    For an example of adding an error, see [#81015](https://github.com/rust-lang/rust/pull/81015).

   For features introducing new syntax, pre-expansion gating should be used instead.
   During parsing, when the new syntax is parsed,
   the symbol must be inserted to the current crate's [`GatedSpans`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_session/parse/struct.GatedSpans.html)
   via `self.psess.gated_spans.gate(sym::my_feature, span)`.

   After being inserted to the gated spans,
   the span must be checked in the [`rustc_ast_passes::feature_gate::check_crate`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_ast_passes/feature_gate/fn.check_crate.html) function,
   which actually denies features.
   Exactly how it is gated depends on the exact type of feature,
   but most likely will use the `gate_all!()` macro.

1. Add a test to ensure the feature cannot be used without a feature gate,
   by creating `tests/ui/feature-gates/feature-gate-$feature_name.rs`.
   You can generate the corresponding `.stderr` file
   by running `./x test tests/ui/feature-gates/ --bless`.

1. Add a section to the unstable book,
   in `src/doc/unstable-book/src/language-features/$feature_name.md`.

1. Write a lot of tests for the new feature, preferably in `tests/ui/$feature_name/`.
   PRs without tests will not be accepted!

1. Get your PR reviewed and land it.
   You have now successfully implemented a feature in Rust!

Source: [`implementing-new-features`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/implementing-new-features.md#stability-in-code).
