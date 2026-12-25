# `clippy::no_effect` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: statements with no effect

## What it does

Checks for statements which have no effect.

## Why is this bad?

Unlike dead code, these statements are actually
executed. However, as they have no effect, all they do is make the code less
readable.

## Example

```rust,no_run
0;
```

Source: [`no_effect.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/no_effect.rs#L18).
