# `clippy::cast_possible_wrap` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: casts that may cause wrapping around the value, e.g., `x as i32` where `x: u32` and `x > i32::MAX`

## What it does

Checks for casts from an unsigned type to a signed type of
the same size, or possibly smaller due to target-dependent integers.
Performing such a cast is a no-op for the compiler (that is, nothing is
changed at the bit level), and the binary representation of the value is
reinterpreted. This can cause wrapping if the value is too big
for the target signed type. However, the cast works as defined, so this lint
is `Allow` by default.

## Why is this bad?

While such a cast is not bad in itself, the results can
be surprising when this is not the intended behavior:

## Example

```rust,no_run
let _ = u32::MAX as i32; // will yield a value of `-1`
```

Use instead:

```rust,no_run
let _ = i32::try_from(u32::MAX).ok();
```

If the wrapping is intended, you can use:

```rust,no_run
let _ = u32::MAX.cast_signed();
let _ = (-1i32).cast_unsigned();
```

Source: [`casts/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/casts/mod.rs#L304).
