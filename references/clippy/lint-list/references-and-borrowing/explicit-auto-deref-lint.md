# `clippy::explicit_auto_deref` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: 1.64.0.

Message: dereferencing when the compiler would automatically dereference

## What it does

Checks for dereferencing expressions which would be covered by auto-deref.

## Why is this bad?

This unnecessarily complicates the code.

## Example

```rust,no_run
let x = String::new();
let y: &str = &*x;
```

Use instead:

```rust,no_run
let x = String::new();
let y: &str = &x;
```

Source: [`dereference.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/dereference.rs#L26).
