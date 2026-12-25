# `clippy::no_effect_replace` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.63.0.

Message: replace with no effect

## What it does

Checks for `replace` statements which have no effect.

## Why is this bad?

It's either a mistake or confusing.

## Example

```rust,no_run
"1234".replace("12", "12");
"1234".replacen("12", "12", 1);
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L2789).
