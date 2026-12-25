# Lint groups: `add_lint_group!`

Lints can be turned on in groups.
These groups are declared in the
[`register_builtins`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint/fn.register_builtins.html) function in [`rustc_lint::lib`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint/index.html).
The `add_lint_group!` macro is used to declare a new group.

For example,

```rust,ignore
add_lint_group!(sess,
    "nonstandard_style",
    NON_CAMEL_CASE_TYPES,
    NON_SNAKE_CASE,
    NON_UPPER_CASE_GLOBALS);
```

This defines the `nonstandard_style` group which turns on the listed lints.
A user can turn on these lints with a `#![warn(nonstandard_style)]` attribute in
the source code, or by passing `-W nonstandard-style` on the command line.

Some lint groups are created automatically in `LintStore::register_lints`.
For instance,
any lint declared with `FutureIncompatibleInfo` where the reason is
`FutureIncompatibilityReason::FutureReleaseError` (the default when
`@future_incompatible` is used in `declare_lint!`), will be added to
the `future_incompatible` lint group.
Editions also have their own lint groups
(e.g., `rust_2021_compatibility`) automatically generated for any lints signaling
future-incompatible code that will break in the specified edition.

Source: [`diagnostics`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/diagnostics.md#lint-groups).
