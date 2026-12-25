# `clippy::ref_binding_to_reference` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.54.0.

Message: `ref` binding to a reference

## What it does

Checks for `ref` bindings which create a reference to a reference.

## Why is this bad?

The address-of operator at the use site is clearer about the need for a reference.

## Example

```rust,no_run
let x = Some("");
if let Some(ref x) = x {
    // use `x` here
}
```

Use instead:

```rust,no_run
let x = Some("");
if let Some(x) = x {
    // use `&x` here
}
```

Source: [`dereference.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/dereference.rs#L118).
