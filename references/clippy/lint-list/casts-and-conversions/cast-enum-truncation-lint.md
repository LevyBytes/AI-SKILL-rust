# `clippy::cast_enum_truncation` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.61.0.

Message: casts from an enum type to an integral type that will truncate the value

## What it does

Checks for casts from an enum type to an integral type that will definitely truncate the
value.

## Why is this bad?

The resulting integral value will not match the value of the variant it came from.

## Example

```rust,no_run
enum E { X = 256 };
let _ = E::X as u8;
```

Source: [`casts/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/casts/mod.rs#L191).
