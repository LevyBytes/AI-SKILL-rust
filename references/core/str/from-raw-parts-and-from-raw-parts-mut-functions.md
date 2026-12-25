# `std::str::from_raw_parts` and `from_raw_parts_mut` functions

## `from_raw_parts`

```rust
#[must_use]
pub const unsafe fn from_raw_parts<'a>(ptr: *const u8, len: usize) -> &'a str
```

`std::str::from_raw_parts`, also `core::str::from_raw_parts`. Nightly-only: `str_from_raw_parts`.

Creates a `&str` from a pointer and a length.

The pointed-to bytes must be valid UTF-8.
If this might not be the case, use `str::from_utf8(slice::from_raw_parts(ptr, len))`,
which will return an `Err` if the data isn't valid UTF-8.

This function is the `str` equivalent of [`slice::from_raw_parts`](../slice/from-raw-parts-and-from-raw-parts-mut-functions.md).
See that function's documentation for safety concerns and examples.

The mutable version of this function is [`from_raw_parts_mut`](#from_raw_parts_mut).

## `from_raw_parts_mut`

```rust
#[must_use]
pub const unsafe fn from_raw_parts_mut<'a>(ptr: *mut u8, len: usize) -> &'a mut str
```

`std::str::from_raw_parts_mut`, also `core::str::from_raw_parts_mut`. Nightly-only: `str_from_raw_parts`.

Creates a `&mut str` from a pointer and a length.

The pointed-to bytes must be valid UTF-8.
If this might not be the case, use `str::from_utf8_mut(slice::from_raw_parts_mut(ptr, len))`,
which will return an `Err` if the data isn't valid UTF-8.

This function is the `str` equivalent of [`slice::from_raw_parts_mut`](../slice/from-raw-parts-and-from-raw-parts-mut-functions.md#from_raw_parts_mut).
See that function's documentation for safety concerns and examples.

The immutable version of this function is [`from_raw_parts`](#from_raw_parts).

Source: [`converts.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/converts.rs#L229).
