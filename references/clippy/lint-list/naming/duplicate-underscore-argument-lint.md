# `clippy::duplicate_underscore_argument` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: function arguments having names which only differ by an underscore

## What it does

Checks for function arguments having the similar names
differing by an underscore.

## Why is this bad?

It affects code readability.

## Example

```rust,no_run
fn foo(a: i32, _a: i32) {}
```

Use instead:

```rust,no_run
fn bar(a: i32, _b: i32) {}
```

Source: [`functions/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/functions/mod.rs#L53).
