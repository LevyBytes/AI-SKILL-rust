# `str`: `as_ptr` and `as_mut_ptr`

## `as_ptr`

```rust
#[must_use]
pub const fn as_ptr(&self) -> *const u8
```

`impl str`. Stable since 1.0.0; const since 1.32.0.

Converts a string slice to a raw pointer.

As string slices are a slice of bytes, the raw pointer points to a
[`u8`](../../integer-types/unsigned-types.md). This pointer will be pointing to the first byte of the string
slice.

The caller must ensure that the returned pointer is never written to.
If you need to mutate the contents of the string slice, use [`as_mut_ptr`](#as_mut_ptr).

### Examples

```rust
let s = "Hello";
let ptr = s.as_ptr();
```

## `as_mut_ptr`

```rust
#[must_use]
pub const fn as_mut_ptr(&mut self) -> *mut u8
```

`impl str`. Stable since 1.36.0; const since 1.83.0.

Converts a mutable string slice to a raw pointer.

As string slices are a slice of bytes, the raw pointer points to a
[`u8`](../../integer-types/unsigned-types.md). This pointer will be pointing to the first byte of the string
slice.

It is your responsibility to make sure that the string slice only gets
modified in a way that it remains valid UTF-8.

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L589).
