# `clippy::unnecessary_operation` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: outer expressions with no effect

## What it does

Checks for expression statements that can be reduced to a
sub-expression.

## Why is this bad?

Expressions by themselves often have no side-effects.
Having such expressions reduces readability.

## Example

```rust,ignore
compute_array()[0];
```

Source: [`no_effect.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/no_effect.rs#L56).
