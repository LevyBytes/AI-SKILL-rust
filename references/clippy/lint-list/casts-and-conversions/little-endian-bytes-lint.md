# `clippy::little_endian_bytes` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.72.0.

Message: disallows usage of the `to_le_bytes` method

## What it does

Checks for the usage of the `to_le_bytes` method and/or the function `from_le_bytes`.

## Why restrict this?

To ensure use of big-endian or the target’s endianness rather than little-endian.

## Example

```rust,ignore
let _x = 2i32.to_le_bytes();
let _y = 2i64.to_le_bytes();
```

Source: [`endian_bytes.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/endian_bytes.rs#L47).
