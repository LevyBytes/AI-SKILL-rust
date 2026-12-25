# `clippy::cast_lossless` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: pre 1.29.0.

Message: casts using `as` that are known to be lossless, e.g., `x as u64` where `x: u8`

## What it does

Checks for casts between numeric types that can be replaced by safe
conversion functions.

## Why is this bad?

Rust's `as` keyword will perform many kinds of conversions, including
silently lossy conversions. Conversion functions such as `i32::from`
will only perform lossless conversions. Using the conversion functions
prevents conversions from becoming silently lossy if the input types
ever change, and makes it clear for people reading the code that the
conversion is lossless.

## Example

```rust,no_run
fn as_u64(x: u8) -> u64 {
    x as u64
}
```

Using `::from` would look like this:

```rust,no_run
fn as_u64(x: u8) -> u64 {
    u64::from(x)
}
```

Source: [`casts/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/casts/mod.rs#L210).
