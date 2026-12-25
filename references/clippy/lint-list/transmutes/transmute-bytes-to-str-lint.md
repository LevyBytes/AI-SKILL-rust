# `clippy::transmute_bytes_to_str` (complexity)

Group: `clippy::complexity`. Default level: warn. Added in: pre 1.29.0.

Message: transmutes from a `&[u8]` to a `&str`

## What it does

Checks for transmutes from a `&[u8]` to a `&str`.

## Why is this bad?

Not every byte slice is a valid UTF-8 string.

## Known problems

- [`from_utf8`](../../../core/str/from-utf8-function.md) which this lint suggests using is slower than `transmute`
as it needs to validate the input.
If you are certain that the input is always a valid UTF-8,
use [`from_utf8_unchecked`](../../../core/str/from-utf8-unchecked-and-unchecked-mut-functions.md) which is as fast as `transmute`
but has a semantically meaningful name.
- You might want to handle errors returned from [`from_utf8`](../../../core/str/from-utf8-function.md) instead of calling `unwrap`.

## Example

```rust,no_run
let b: &[u8] = &[1_u8, 2_u8];
unsafe {
    let _: &str = std::mem::transmute(b); // where b: &[u8]
}

// should be:
let _ = std::str::from_utf8(b).unwrap();
```

Source: [`transmute/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/transmute/mod.rs#L155).
