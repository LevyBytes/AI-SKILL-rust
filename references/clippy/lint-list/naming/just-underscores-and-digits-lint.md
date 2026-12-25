# `clippy::just_underscores_and_digits` (style)

Group: `clippy::style`. Default level: warn. Added in: pre 1.29.0.

Message: unclear name

## What it does

Checks if you have variables whose name consists of just
underscores and digits.

## Why is this bad?

It's hard to memorize what a variable means without a
descriptive name.

## Example

```rust,no_run
let _1 = 1;
let ___1 = 1;
let __1___2 = 11;
```

Source: [`non_expressive_names.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/non_expressive_names.rs#L12).
