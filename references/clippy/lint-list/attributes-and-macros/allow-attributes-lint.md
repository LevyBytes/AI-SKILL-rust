# `clippy::allow_attributes` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.70.0.

Message: `#[allow]` will not trigger if a warning isn't found. `#[expect]` triggers if there are no warnings.

## What it does

Checks for usage of the `#[allow]` attribute and suggests replacing it with
the `#[expect]` attribute (See [RFC 2383](https://rust-lang.github.io/rfcs/2383-lint-reasons.html))

This lint only warns outer attributes (`#[allow]`), as inner attributes
(`#![allow]`) are usually used to enable or disable lints on a global scale.

## Why is this bad?

`#[expect]` attributes suppress the lint emission, but emit a warning, if
the expectation is unfulfilled. This can be useful to be notified when the
lint is no longer triggered.

## Example

```rust,ignore
#[allow(unused_mut)]
fn foo() -> usize {
    let mut a = Vec::new();
    a.len()
}
```

Use instead:

```rust,ignore
#[expect(unused_mut)]
fn foo() -> usize {
    let mut a = Vec::new();
    a.len()
}
```

## Configuration

- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`attrs/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/attrs/mod.rs#L26).
