# Feature gate checking: definitions and collecting `#![feature]`

For the how-to steps to add, remove, rename, or stabilize feature gates,
see [Feature gates](../../contributing-to-rust/feature-gates.md).

Feature gates prevent usage of unstable language and library features without a
nightly-only `#![feature(...)]` opt-in.
This chapter documents the implementation
of feature gating: where gates are defined, how they are enabled, and how usage is verified.

## Feature Definitions

All feature gate definitions are located in the `rustc_feature` crate:

- **Unstable features** are declared in [`rustc_feature/src/unstable.rs`](https://github.com/rust-lang/rust/blob/HEAD/compiler/rustc_feature/src/unstable.rs) via
  the `declare_features!` macro.
  This associates features with issue numbers and tracking metadata.
- **Accepted features** (stabilized) are listed in [`rustc_feature/src/accepted.rs`](https://github.com/rust-lang/rust/blob/HEAD/compiler/rustc_feature/src/accepted.rs).
- **Removed features** (explicitly disallowed) are listed in [`rustc_feature/src/removed.rs`](https://github.com/rust-lang/rust/blob/HEAD/compiler/rustc_feature/src/removed.rs).
- **Gated built-in attributes and cfgs** are declared in [`rustc_feature/src/builtin_attrs.rs`](https://github.com/rust-lang/rust/blob/HEAD/compiler/rustc_feature/src/builtin_attrs.rs).

The [`rustc_feature::Features`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_feature/struct.Features.html) type represents the **active feature set** for a crate.
Helpers like `enabled`, `incomplete`, and `internal` are used during compilation to check status.

## Collecting Features

Before AST validation or expansion, `rustc` collects crate-level
`#![feature(...)]` attributes to build the active `Features` set.

- The collection happens in [`rustc_expand/src/config.rs`](https://github.com/rust-lang/rust/blob/HEAD/compiler/rustc_expand/src/config.rs) in [`features`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_expand/config/fn.features.html).
- Each `#![feature]` entry is classified against the `unstable`, `accepted`, and `removed` tables:
  - **Removed** features cause an immediate error.
  - **Accepted** features are recorded but do not require nightly.
    On stable/beta, `maybe_stage_features` in
    [`rustc_ast_passes/src/feature_gate.rs`](https://github.com/rust-lang/rust/blob/HEAD/compiler/rustc_ast_passes/src/feature_gate.rs) emits the non-nightly
    diagnostic and lists stable features, which is where the "already
    stabilized" messaging comes from.
  - **Unstable** features are recorded as enabled.
  - Unknown features are treated as **library features** and validated later.
- With `-Z allow-features=...`, any **unstable** or **unknown** feature
  not in the allowlist is rejected.
- [`RUSTC_BOOTSTRAP`](../../../unstable-features/compiler-environment-variables/rustc-bootstrap-variable.md) feeds into `UnstableFeatures::from_environment`.
  This variable controls whether the compiler is treated as "nightly", allowing
  feature gates to be bypassed during bootstrapping or explicitly disabled (`-1`).

Source: [`feature-gate-check`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/feature-gate-check.md).
