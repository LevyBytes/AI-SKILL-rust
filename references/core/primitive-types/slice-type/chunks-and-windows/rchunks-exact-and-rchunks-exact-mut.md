# `slice`: `rchunks_exact` and `rchunks_exact_mut`

## `rchunks_exact`

```rust
pub fn rchunks_exact(&self, chunk_size: usize) -> RChunksExact<'_, T>
```

`impl<T> [T]`. Stable since 1.31.0; const is nightly-only: `const_slice_make_iter`.

Returns an iterator over `chunk_size` elements of the slice at a time, starting at the
end of the slice.

The chunks are slices and do not overlap. If `chunk_size` does not divide the length of the
slice, then the last up to `chunk_size-1` elements will be omitted and can be retrieved
from the `remainder` function of the iterator.

Due to each chunk having exactly `chunk_size` elements, the compiler can often optimize the
resulting code better than in the case of [`rchunks`](rchunks-and-rchunks-mut.md#rchunks).

See [`rchunks`](rchunks-and-rchunks-mut.md#rchunks) for a variant of this iterator that also returns the remainder as a smaller
chunk, and [`chunks_exact`](chunks-exact-and-chunks-exact-mut.md#chunks_exact) for the same iterator but starting at the beginning of the
slice.

If your `chunk_size` is a constant, consider using [`as_rchunks`](as-rchunks-and-as-rchunks-mut.md#as_rchunks) instead, which will
give references to arrays of exactly that length, rather than slices.

### Panics

Panics if `chunk_size` is zero.

### Examples

```rust
let slice = ['l', 'o', 'r', 'e', 'm'];
let mut iter = slice.rchunks_exact(2);
assert_eq!(iter.next().unwrap(), &['e', 'm']);
assert_eq!(iter.next().unwrap(), &['o', 'r']);
assert!(iter.next().is_none());
assert_eq!(iter.remainder(), &['l']);
```

## `rchunks_exact_mut`

```rust
pub fn rchunks_exact_mut(&mut self, chunk_size: usize) -> RChunksExactMut<'_, T>
```

`impl<T> [T]`. Stable since 1.31.0; const is nightly-only: `const_slice_make_iter`.

Returns an iterator over `chunk_size` elements of the slice at a time, starting at the end
of the slice.

The chunks are mutable slices, and do not overlap. If `chunk_size` does not divide the
length of the slice, then the last up to `chunk_size-1` elements will be omitted and can be
retrieved from the `into_remainder` function of the iterator.

Due to each chunk having exactly `chunk_size` elements, the compiler can often optimize the
resulting code better than in the case of [`chunks_mut`](chunks-and-chunks-mut.md#chunks_mut).

See [`rchunks_mut`](rchunks-and-rchunks-mut.md#rchunks_mut) for a variant of this iterator that also returns the remainder as a
smaller chunk, and [`chunks_exact_mut`](chunks-exact-and-chunks-exact-mut.md#chunks_exact_mut) for the same iterator but starting at the beginning
of the slice.

If your `chunk_size` is a constant, consider using [`as_rchunks_mut`](as-rchunks-and-as-rchunks-mut.md#as_rchunks_mut) instead, which will
give references to arrays of exactly that length, rather than slices.

### Panics

Panics if `chunk_size` is zero.

### Examples

```rust
let v = &mut [0, 0, 0, 0, 0];
let mut count = 1;

for chunk in v.rchunks_exact_mut(2) {
    for elem in chunk.iter_mut() {
        *elem += count;
    }
    count += 1;
}
assert_eq!(v, &[0, 2, 2, 1, 1]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L1786).
