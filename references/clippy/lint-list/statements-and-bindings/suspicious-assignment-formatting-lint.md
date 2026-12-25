# `clippy::suspicious_assignment_formatting` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: pre 1.29.0.

Message: suspicious formatting of `*=`, `-=` or `!=`

## What it does

Checks for usage of the non-existent `=*`, `=!` and `=-`
operators.

## Why is this bad?

This is either a typo of `*=`, `!=` or `-=` or
confusing.

## Example

```rust,ignore
a =- 42; // confusing, should it be `a -= 42` or `a = -42`?
```

Source: [`formatting.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/formatting.rs#L54).
