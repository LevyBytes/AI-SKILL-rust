# `NonNull`: `len` and `is_empty` for slices

## `len`

```rust
#[must_use]
pub const fn len(self) -> usize
```

`impl<T> NonNull<[T]>`. Stable since 1.63.0; const since 1.63.0.

Returns the length of a non-null raw slice.

The returned value is the number of **elements**, not the number of bytes.

This function is safe, even when the non-null raw slice cannot be dereferenced to a slice
because the pointer does not have a valid address.

### Examples

```rust
use std::ptr::NonNull;

let slice: NonNull<[i8]> = NonNull::slice_from_raw_parts(NonNull::dangling(), 3);
assert_eq!(slice.len(), 3);
```

## `is_empty`

```rust
#[must_use]
pub const fn is_empty(self) -> bool
```

`impl<T> NonNull<[T]>`. Stable since 1.79.0; const since 1.79.0.

Returns `true` if the non-null raw slice has a length of 0.

### Examples

```rust
use std::ptr::NonNull;

let slice: NonNull<[i8]> = NonNull::slice_from_raw_parts(NonNull::dangling(), 3);
assert!(!slice.is_empty());
```

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L1417).
