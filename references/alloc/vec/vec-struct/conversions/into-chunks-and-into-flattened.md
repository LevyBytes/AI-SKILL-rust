# `Vec`: grouping and flattening arrays with `into_chunks` and `into_flattened`

## `into_chunks`

```rust
pub fn into_chunks<const N: usize>(self) -> Vec<[T; N], A>
```

`impl<T, A: Allocator> Vec<T, A>`. Nightly-only: `vec_into_chunks`.

Groups every `N` elements in the `Vec<T>` into chunks to produce a `Vec<[T; N]>`, dropping
elements in the remainder. `N` must be greater than zero.

If the capacity is not a multiple of the chunk size, the buffer will shrink down to the
nearest multiple with a reallocation or deallocation.

This function can be used to reverse [`Vec::into_flattened`](#into_flattened).

### Examples

```rust
#![feature(vec_into_chunks)]

let vec = vec![0, 1, 2, 3, 4, 5, 6, 7];
assert_eq!(vec.into_chunks::<3>(), [[0, 1, 2], [3, 4, 5]]);

let vec = vec![0, 1, 2, 3];
let chunks: Vec<[u8; 10]> = vec.into_chunks();
assert!(chunks.is_empty());

let flat = vec![0; 8 * 8 * 8];
let reshaped: Vec<[[[u8; 8]; 8]; 8]> = flat.into_chunks().into_chunks().into_chunks();
assert_eq!(reshaped.len(), 1);
```

## `into_flattened`

```rust
pub fn into_flattened(self) -> Vec<T, A>
```

`impl<T, A: Allocator, const N: usize> Vec<[T; N], A>`. Stable since 1.80.0.

Takes a `Vec<[T; N]>` and flattens it into a `Vec<T>`.

### Panics

Panics if the length of the resulting vector would overflow a `usize`.

This is only possible when flattening a vector of arrays of zero-sized
types, and thus tends to be irrelevant in practice. If
`size_of::<T>() > 0`, this will never panic.

### Examples

```rust
let mut vec = vec![[1, 2, 3], [4, 5, 6], [7, 8, 9]];
assert_eq!(vec.pop(), Some([7, 8, 9]));

let mut flattened = vec.into_flattened();
assert_eq!(flattened.pop(), Some(6));
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L3382).
