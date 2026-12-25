# `clippy::duplicated_attributes` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.79.0.

Message: duplicated attribute

## What it does

Checks for attributes that appear two or more times.

## Why is this bad?

Repeating an attribute on the same item (or globally on the same crate)
is unnecessary and doesn't have an effect.

## Example

```rust,no_run
#[allow(dead_code)]
#[allow(dead_code)]
fn foo() {}
```

Use instead:

```rust,no_run
#[allow(dead_code)]
fn foo() {}
```

Source: [`attrs/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/attrs/mod.rs#L185).
