# `Box`: boxed slices and arrays with `into_boxed_slice`, `into_array` and `TryFrom`

## `into_boxed_slice`

```rust
pub fn into_boxed_slice(boxed: Self) -> Box<[T], A>
```

`impl<T, A: Allocator> Box<T, A>`. Nightly-only: `box_into_boxed_slice`.

Converts a `Box<T>` into a `Box<[T]>`

This conversion does not allocate on the heap and happens in place.

## `into_array`

```rust
pub fn into_array<const N: usize>(self) -> Result<Box<[T; N], A>, Self>
```

`impl<T, A: Allocator> Box<[T], A>`. Nightly-only: `alloc_slice_into_array`.

Converts the boxed slice into a boxed array.

This operation does not reallocate; the underlying array of the slice is simply reinterpreted as an array type.

### Errors

Returns the original `Box<[T]>` in the `Err` variant if `self.len()` does not equal `N`.

### Examples

```rust
#![feature(alloc_slice_into_array)]
let box_slice: Box<[i32]> = Box::new([1, 2, 3]);

let box_array: Box<[i32; 3]> = box_slice.into_array().unwrap();
```

## `TryFrom<Box<[T], A>>` for `Box<[T; N], A>`

```rust
impl<T, const N: usize, A: Allocator> TryFrom<Box<[T], A>> for Box<[T; N], A> {
    fn try_from(boxed_slice: Box<[T], A>) -> Result<Self, Self::Error>;
}
```

Stable since 1.43.0.

Attempts to convert a `Box<[T]>` into a `Box<[T; N]>`.

The conversion occurs in-place and does not require a
new memory allocation.

### Errors

Returns the old `Box<[T]>` in the `Err` variant if
`boxed_slice.len()` does not equal `N`.

## `TryFrom<Vec<T, A>>` for `Box<[T; N], A>`

```rust
impl<T, const N: usize, A: Allocator> TryFrom<Vec<T, A>> for Box<[T; N], A> {
    fn try_from(vec: Vec<T, A>) -> Result<Self, Self::Error>;
}
```

Stable since 1.66.0.

Attempts to convert a `Vec<T>` into a `Box<[T; N]>`.

Like [`Vec::into_boxed_slice`](../../../vec/vec-struct/conversions/into-boxed-slice-and-into-array.md#into_boxed_slice), this is in-place if `vec.capacity() == N`,
but will require a reallocation otherwise.

### Errors

Returns the original `Vec<T>` in the `Err` variant if
`boxed_slice.len()` does not equal `N`.

### Examples

This can be used with [`vec!`](../../../vec-macro.md) to create an array on the heap:

```rust
let state: Box<[f32; 100]> = vec![1.0; 100].try_into().unwrap();
assert_eq!(state.len(), 100);
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L656), [`convert.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed/convert.rs).
