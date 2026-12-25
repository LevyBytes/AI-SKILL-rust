# `clippy::cast_slice_from_raw_parts` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.65.0.

Message: casting a slice created from a pointer and length to a slice pointer

## What it does

Checks for a raw slice being cast to a slice pointer

## Why is this bad?

This can result in multiple `&mut` references to the same location when only a pointer is
required.
`ptr::slice_from_raw_parts` is a safe alternative that doesn't require
the same [safety requirements](../../../core/slice/from-raw-parts-and-from-raw-parts-mut-functions.md#safety) to be upheld.

## Example

```rust,ignore
let _: *const [u8] = std::slice::from_raw_parts(ptr, len) as *const _;
let _: *mut [u8] = std::slice::from_raw_parts_mut(ptr, len) as *mut _;
```

Use instead:

```rust,ignore
let _: *const [u8] = std::ptr::slice_from_raw_parts(ptr, len);
let _: *mut [u8] = std::ptr::slice_from_raw_parts_mut(ptr, len);
```

Source: [`casts/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/casts/mod.rs#L461).
