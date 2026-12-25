# `clippy::host_endian_bytes` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.72.0.

Message: disallows usage of the `to_ne_bytes` method

## What it does

Checks for the usage of the `to_ne_bytes` method and/or the function `from_ne_bytes`.

## Why restrict this?

To ensure use of explicitly chosen endianness rather than the target’s endianness,
such as when implementing network protocols or file formats rather than FFI.

## Example

```rust,ignore
let _x = 2i32.to_ne_bytes();
let _y = 2i64.to_ne_bytes();
```

Source: [`endian_bytes.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/endian_bytes.rs#L28).
