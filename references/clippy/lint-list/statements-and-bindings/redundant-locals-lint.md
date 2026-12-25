# `clippy::redundant_locals` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.73.0.

Message: redundant redefinition of a local binding

## What it does

Checks for redundant redefinitions of local bindings.

## Why is this bad?

Redundant redefinitions of local bindings do not change behavior other than variable's lifetimes and are likely to be unintended.

These rebindings can be intentional to shorten the lifetimes of variables because they affect when the `Drop` implementation is called. Other than that, they do not affect your code's meaning but they _may_ affect `rustc`'s stack allocation.

## Example

```rust,no_run
let a = 0;
let a = a;

fn foo(b: i32) {
    let b = b;
}
```

Use instead:

```rust,no_run
let a = 0;
// no redefinition with the same name

fn foo(b: i32) {
  // no redefinition with the same name
}
```

Source: [`redundant_locals.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/redundant_locals.rs#L13).
