# `slice`: `chunks_exact` and `chunks_exact_mut`

## `chunks_exact`

```rust
pub fn chunks_exact(&self, chunk_size: usize) -> ChunksExact<'_, T>
```

`impl<T> [T]`. Stable since 1.31.0; const is nightly-only: `const_slice_make_iter`.

Returns an iterator over `chunk_size` elements of the slice at a time, starting at the
beginning of the slice.

The chunks are slices and do not overlap. If `chunk_size` does not divide the length of the
slice, then the last up to `chunk_size-1` elements will be omitted and can be retrieved
from the `remainder` function of the iterator.

Due to each chunk having exactly `chunk_size` elements, the compiler can often optimize the
resulting code better than in the case of [`chunks`](chunks-and-chunks-mut.md#chunks).

See [`chunks`](chunks-and-chunks-mut.md#chunks) for a variant of this iterator that also returns the remainder as a smaller
chunk, and [`rchunks_exact`](rchunks-exact-and-rchunks-exact-mut.md#rchunks_exact) for the same iterator but starting at the end of the slice.

If your `chunk_size` is a constant, consider using [`as_chunks`](as-chunks-and-as-chunks-mut.md#as_chunks) instead, which will
give references to arrays of exactly that length, rather than slices.

### Panics

Panics if `chunk_size` is zero.

### Examples

```rust
let slice = ['l', 'o', 'r', 'e', 'm'];
let mut iter = slice.chunks_exact(2);
assert_eq!(iter.next().unwrap(), &['l', 'o']);
assert_eq!(iter.next().unwrap(), &['r', 'e']);
assert!(iter.next().is_none());
assert_eq!(iter.remainder(), &['m']);
```

## `chunks_exact_mut`

```rust
pub fn chunks_exact_mut(&mut self, chunk_size: usize) -> ChunksExactMut<'_, T>
```

`impl<T> [T]`. Stable since 1.31.0; const is nightly-only: `const_slice_make_iter`.

Returns an iterator over `chunk_size` elements of the slice at a time, starting at the
beginning of the slice.

The chunks are mutable slices, and do not overlap. If `chunk_size` does not divide the
length of the slice, then the last up to `chunk_size-1` elements will be omitted and can be
retrieved from the `into_remainder` function of the iterator.

Due to each chunk having exactly `chunk_size` elements, the compiler can often optimize the
resulting code better than in the case of [`chunks_mut`](chunks-and-chunks-mut.md#chunks_mut).

See [`chunks_mut`](chunks-and-chunks-mut.md#chunks_mut) for a variant of this iterator that also returns the remainder as a
smaller chunk, and [`rchunks_exact_mut`](rchunks-exact-and-rchunks-exact-mut.md#rchunks_exact_mut) for the same iterator but starting at the end of
the slice.

If your `chunk_size` is a constant, consider using [`as_chunks_mut`](as-chunks-and-as-chunks-mut.md#as_chunks_mut) instead, which will
give references to arrays of exactly that length, rather than slices.

### Panics

Panics if `chunk_size` is zero.

### Examples

```rust
let v = &mut [0, 0, 0, 0, 0];
let mut count = 1;

for chunk in v.chunks_exact_mut(2) {
    for elem in chunk.iter_mut() {
        *elem += count;
    }
    count += 1;
}
assert_eq!(v, &[1, 1, 2, 2, 0]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L1243).
