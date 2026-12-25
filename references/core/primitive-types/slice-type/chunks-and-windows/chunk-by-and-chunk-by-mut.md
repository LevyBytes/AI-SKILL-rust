# `slice`: `chunk_by` and `chunk_by_mut`

## `chunk_by`

```rust
pub fn chunk_by<F>(&self, pred: F) -> ChunkBy<'_, T, F>
where
    F: FnMut(&T, &T) -> bool,
```

`impl<T> [T]`. Stable since 1.77.0; const is nightly-only: `const_slice_make_iter`.

Returns an iterator over the slice producing non-overlapping runs
of elements using the predicate to separate them.

The predicate is called for every pair of consecutive elements,
meaning that it is called on `slice[0]` and `slice[1]`,
followed by `slice[1]` and `slice[2]`, and so on.

### Examples

```rust
let slice = &[1, 1, 1, 3, 3, 2, 2, 2];

let mut iter = slice.chunk_by(|a, b| a == b);

assert_eq!(iter.next(), Some(&[1, 1, 1][..]));
assert_eq!(iter.next(), Some(&[3, 3][..]));
assert_eq!(iter.next(), Some(&[2, 2, 2][..]));
assert_eq!(iter.next(), None);
```

This method can be used to extract the sorted subslices:

```rust
let slice = &[1, 1, 2, 3, 2, 3, 2, 3, 4];

let mut iter = slice.chunk_by(|a, b| a <= b);

assert_eq!(iter.next(), Some(&[1, 1, 2, 3][..]));
assert_eq!(iter.next(), Some(&[2, 3][..]));
assert_eq!(iter.next(), Some(&[2, 3, 4][..]));
assert_eq!(iter.next(), None);
```

## `chunk_by_mut`

```rust
pub fn chunk_by_mut<F>(&mut self, pred: F) -> ChunkByMut<'_, T, F>
where
    F: FnMut(&T, &T) -> bool,
```

`impl<T> [T]`. Stable since 1.77.0; const is nightly-only: `const_slice_make_iter`.

Returns an iterator over the slice producing non-overlapping mutable
runs of elements using the predicate to separate them.

The predicate is called for every pair of consecutive elements,
meaning that it is called on `slice[0]` and `slice[1]`,
followed by `slice[1]` and `slice[2]`, and so on.

### Examples

```rust
let slice = &mut [1, 1, 1, 3, 3, 2, 2, 2];

let mut iter = slice.chunk_by_mut(|a, b| a == b);

assert_eq!(iter.next(), Some(&mut [1, 1, 1][..]));
assert_eq!(iter.next(), Some(&mut [3, 3][..]));
assert_eq!(iter.next(), Some(&mut [2, 2, 2][..]));
assert_eq!(iter.next(), None);
```

This method can be used to extract the sorted subslices:

```rust
let slice = &mut [1, 1, 2, 3, 2, 3, 2, 3, 4];

let mut iter = slice.chunk_by_mut(|a, b| a <= b);

assert_eq!(iter.next(), Some(&mut [1, 1, 2, 3][..]));
assert_eq!(iter.next(), Some(&mut [2, 3][..]));
assert_eq!(iter.next(), Some(&mut [2, 3, 4][..]));
assert_eq!(iter.next(), None);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L1875).
