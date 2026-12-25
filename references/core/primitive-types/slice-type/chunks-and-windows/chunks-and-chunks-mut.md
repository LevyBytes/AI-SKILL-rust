# `slice`: `chunks` and `chunks_mut`

## `chunks`

```rust
pub fn chunks(&self, chunk_size: usize) -> Chunks<'_, T>
```

`impl<T> [T]`. Stable since 1.0.0; const is nightly-only: `const_slice_make_iter`.

Returns an iterator over `chunk_size` elements of the slice at a time, starting at the
beginning of the slice.

The chunks are slices and do not overlap. If `chunk_size` does not divide the length of the
slice, then the last chunk will not have length `chunk_size`.

See [`chunks_exact`](chunks-exact-and-chunks-exact-mut.md#chunks_exact) for a variant of this iterator that returns chunks of always exactly
`chunk_size` elements, and [`rchunks`](rchunks-and-rchunks-mut.md#rchunks) for the same iterator but starting at the end of the
slice.

If your `chunk_size` is a constant, consider using [`as_chunks`](as-chunks-and-as-chunks-mut.md#as_chunks) instead, which will
give references to arrays of exactly that length, rather than slices.

### Panics

Panics if `chunk_size` is zero.

### Examples

```rust
let slice = ['l', 'o', 'r', 'e', 'm'];
let mut iter = slice.chunks(2);
assert_eq!(iter.next().unwrap(), &['l', 'o']);
assert_eq!(iter.next().unwrap(), &['r', 'e']);
assert_eq!(iter.next().unwrap(), &['m']);
assert!(iter.next().is_none());
```

## `chunks_mut`

```rust
pub fn chunks_mut(&mut self, chunk_size: usize) -> ChunksMut<'_, T>
```

`impl<T> [T]`. Stable since 1.0.0; const is nightly-only: `const_slice_make_iter`.

Returns an iterator over `chunk_size` elements of the slice at a time, starting at the
beginning of the slice.

The chunks are mutable slices, and do not overlap. If `chunk_size` does not divide the
length of the slice, then the last chunk will not have length `chunk_size`.

See [`chunks_exact_mut`](chunks-exact-and-chunks-exact-mut.md#chunks_exact_mut) for a variant of this iterator that returns chunks of always
exactly `chunk_size` elements, and [`rchunks_mut`](rchunks-and-rchunks-mut.md#rchunks_mut) for the same iterator but starting at
the end of the slice.

If your `chunk_size` is a constant, consider using [`as_chunks_mut`](as-chunks-and-as-chunks-mut.md#as_chunks_mut) instead, which will
give references to arrays of exactly that length, rather than slices.

### Panics

Panics if `chunk_size` is zero.

### Examples

```rust
let v = &mut [0, 0, 0, 0, 0];
let mut count = 1;

for chunk in v.chunks_mut(2) {
    for elem in chunk.iter_mut() {
        *elem += count;
    }
    count += 1;
}
assert_eq!(v, &[1, 1, 2, 2, 3]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L1156).
