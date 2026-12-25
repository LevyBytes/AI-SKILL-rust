# `clippy::extra_unused_type_parameters` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.69.0.

Message: unused type parameters in function definitions

## What it does

Checks for type parameters in generics that are never used anywhere else.

## Why is this bad?

Functions cannot infer the value of unused type parameters; therefore, calling them
requires using a turbofish, which serves no purpose but to satisfy the compiler.

## Example

```rust,no_run
fn unused_ty<T>(x: u8) {
    // ..
}
```

Use instead:

```rust,no_run
fn no_unused_ty(x: u8) {
    // ..
}
```

Source: [`extra_unused_type_parameters.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/extra_unused_type_parameters.rs#L16).
