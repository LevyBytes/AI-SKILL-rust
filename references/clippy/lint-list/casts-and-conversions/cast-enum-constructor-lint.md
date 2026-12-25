# `clippy::cast_enum_constructor` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.61.0.

Message: casts from an enum tuple constructor to an integer

## What it does

Checks for casts from an enum tuple constructor to an integer.

## Why is this bad?

The cast is easily confused with casting a c-like enum value to an integer.

## Example

```rust,no_run
enum E { X(i32) };
let _ = E::X as usize;
```

Source: [`casts/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/casts/mod.rs#L173).
