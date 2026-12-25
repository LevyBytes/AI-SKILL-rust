# `clippy::if_same_then_else` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: `if` with the same `then` and `else` blocks

## What it does

Checks for `if/else` with the same body as the *then* part
and the *else* part.

## Why is this bad?

This is probably a copy & paste error.

## Example

```rust,ignore
let foo = if … {
    42
} else {
    42
};
```

Source: [`ifs/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/ifs/mod.rs#L65).
