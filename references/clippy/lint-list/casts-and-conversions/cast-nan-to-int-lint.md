# `clippy::cast_nan_to_int` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.66.0.

Message: casting a known floating-point NaN into an integer

## What it does

Checks for a known NaN float being cast to an integer

## Why is this bad?

NaNs are cast into zero, so one could simply use this and make the
code more readable. The lint could also hint at a programmer error.

## Example

```rust,ignore
let _ = (0.0_f32 / 0.0) as u64;
```

Use instead:

```rust,ignore
let _ = 0_u64;
```

Source: [`casts/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/casts/mod.rs#L243).
