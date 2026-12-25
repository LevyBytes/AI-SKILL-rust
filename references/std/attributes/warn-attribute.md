# Attribute `warn`

Emits a warning during compilation when a lint check failed.

Unlike [`deny`](deny-attribute.md) or [`forbid`](forbid-attribute.md), `warn` does not produce a hard error: the compilation
continues, but the compiler emits a warning message. `warn` can be overridden by [`allow`](allow-attribute.md),
[`deny`](deny-attribute.md), and [`forbid`](forbid-attribute.md).

Example:

```rust,compile_fail
#![allow(unused)]

#[warn(unused)] // We override the allowed `unused` lint.
fn foo() {
    // This lint warns by default even without #[warn(unused)] being explicitly set
    let x = 42; // warning: unused variable `x`
}
```

Many lints, including `unused`, are already set to `warn` by default so this attribute is
mainly useful for lints that are normally [`allow`](allow-attribute.md) by default.

Multiple lints can be set to `warn` at once:

```rust,compile_fail
#[warn(unused_mut, unused_variables)]
fn main() {
    let mut x = 42;
}
```

[Finding the supported lint checks and their default settings](deny-attribute.md).

For more information, see the Reference on [the `warn` attribute](../../language/attributes/diagnostics/lint-levels-allow-expect-warn-deny-forbid.md#lint-check-attributes).

Source: [`attribute_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/attribute_docs.rs#L307).
