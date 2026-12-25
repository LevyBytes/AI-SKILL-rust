# `Arc`: `into_array`

```rust
pub fn into_array<const N: usize>(self) -> Result<Arc<[T; N], A>, Self>
```

`impl<T, A: Allocator> Arc<[T], A>`. Nightly-only: `alloc_slice_into_array`.

Converts the reference-counted slice into a reference-counted array.

This operation does not reallocate; the underlying array of the slice is simply reinterpreted as an array type.

## Errors

Returns the original `Arc<[T]>` in the `Err` variant if `self.len()` does not equal `N`.

## Examples

```rust
#![feature(alloc_slice_into_array)]
use std::sync::Arc;

let arc_slice: Arc<[i32]> = Arc::new([1, 2, 3]);

let arc_array: Arc<[i32; 3]> = arc_slice.into_array().unwrap();
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L1458).
