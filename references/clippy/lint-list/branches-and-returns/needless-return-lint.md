# `clippy::needless_return` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: using a return statement like `return expr;` where an expression would suffice

## What it does

Checks for return statements at the end of a block.

## Why is this bad?

Removing the `return` and semicolon will make the code
more rusty.

## Example

```rust,no_run
fn foo(x: usize) -> usize {
    return x;
}
```

simplify to

```rust,no_run
fn foo(x: usize) -> usize {
    x
}
```

Source: [`returns/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/returns/mod.rs#L45).
