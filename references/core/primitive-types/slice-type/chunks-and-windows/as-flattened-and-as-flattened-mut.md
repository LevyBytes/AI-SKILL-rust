# `slice`: `as_flattened` and `as_flattened_mut`

## `as_flattened`

```rust
pub const fn as_flattened(&self) -> &[T]
```

`impl<T, const N: usize> [[T; N]]`. Stable since 1.80.0; const since 1.87.0.

Takes a `&[[T; N]]`, and flattens it to a `&[T]`.

For the opposite operation, see [`as_chunks`](as-chunks-and-as-chunks-mut.md#as_chunks) and [`as_rchunks`](as-rchunks-and-as-rchunks-mut.md#as_rchunks).

### Panics

This panics if the length of the resulting slice would overflow a `usize`.

This is only possible when flattening a slice of arrays of zero-sized
types, and thus tends to be irrelevant in practice. If
`size_of::<T>() > 0`, this will never panic.

### Examples

```rust
assert_eq!([[1, 2, 3], [4, 5, 6]].as_flattened(), &[1, 2, 3, 4, 5, 6]);

assert_eq!(
    [[1, 2, 3], [4, 5, 6]].as_flattened(),
    [[1, 2], [3, 4], [5, 6]].as_flattened(),
);

let slice_of_empty_arrays: &[[i32; 0]] = &[[], [], [], [], []];
assert!(slice_of_empty_arrays.as_flattened().is_empty());

let empty_slice_of_arrays: &[[u32; 10]] = &[];
assert!(empty_slice_of_arrays.as_flattened().is_empty());
```

## `as_flattened_mut`

```rust
pub const fn as_flattened_mut(&mut self) -> &mut [T]
```

`impl<T, const N: usize> [[T; N]]`. Stable since 1.80.0; const since 1.87.0.

Takes a `&mut [[T; N]]`, and flattens it to a `&mut [T]`.

For the opposite operation, see [`as_chunks_mut`](as-chunks-and-as-chunks-mut.md#as_chunks_mut) and [`as_rchunks_mut`](as-rchunks-and-as-rchunks-mut.md#as_rchunks_mut).

### Panics

This panics if the length of the resulting slice would overflow a `usize`.

This is only possible when flattening a slice of arrays of zero-sized
types, and thus tends to be irrelevant in practice. If
`size_of::<T>() > 0`, this will never panic.

### Examples

```rust
fn add_5_to_all(slice: &mut [i32]) {
    for i in slice {
        *i += 5;
    }
}

let mut array = [[1, 2, 3], [4, 5, 6], [7, 8, 9]];
add_5_to_all(array.as_flattened_mut());
assert_eq!(array, [[6, 7, 8], [9, 10, 11], [12, 13, 14]]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L5464).
