# `slice`: `rchunks` and `rchunks_mut`

## `rchunks`

```rust
pub fn rchunks(&self, chunk_size: usize) -> RChunks<'_, T>
```

`impl<T> [T]`. Stable since 1.31.0; const is nightly-only: `const_slice_make_iter`.

Returns an iterator over `chunk_size` elements of the slice at a time, starting at the end
of the slice.

The chunks are slices and do not overlap. If `chunk_size` does not divide the length of the
slice, then the last chunk will not have length `chunk_size`.

See [`rchunks_exact`](rchunks-exact-and-rchunks-exact-mut.md#rchunks_exact) for a variant of this iterator that returns chunks of always exactly
`chunk_size` elements, and [`chunks`](chunks-and-chunks-mut.md#chunks) for the same iterator but starting at the beginning
of the slice.

If your `chunk_size` is a constant, consider using [`as_rchunks`](as-rchunks-and-as-rchunks-mut.md#as_rchunks) instead, which will
give references to arrays of exactly that length, rather than slices.

### Panics

Panics if `chunk_size` is zero.

### Examples

```rust
let slice = ['l', 'o', 'r', 'e', 'm'];
let mut iter = slice.rchunks(2);
assert_eq!(iter.next().unwrap(), &['e', 'm']);
assert_eq!(iter.next().unwrap(), &['o', 'r']);
assert_eq!(iter.next().unwrap(), &['l']);
assert!(iter.next().is_none());
```

## `rchunks_mut`

```rust
pub fn rchunks_mut(&mut self, chunk_size: usize) -> RChunksMut<'_, T>
```

`impl<T> [T]`. Stable since 1.31.0; const is nightly-only: `const_slice_make_iter`.

Returns an iterator over `chunk_size` elements of the slice at a time, starting at the end
of the slice.

The chunks are mutable slices, and do not overlap. If `chunk_size` does not divide the
length of the slice, then the last chunk will not have length `chunk_size`.

See [`rchunks_exact_mut`](rchunks-exact-and-rchunks-exact-mut.md#rchunks_exact_mut) for a variant of this iterator that returns chunks of always
exactly `chunk_size` elements, and [`chunks_mut`](chunks-and-chunks-mut.md#chunks_mut) for the same iterator but starting at the
beginning of the slice.

If your `chunk_size` is a constant, consider using [`as_rchunks_mut`](as-rchunks-and-as-rchunks-mut.md#as_rchunks_mut) instead, which will
give references to arrays of exactly that length, rather than slices.

### Panics

Panics if `chunk_size` is zero.

### Examples

```rust
let v = &mut [0, 0, 0, 0, 0];
let mut count = 1;

for chunk in v.rchunks_mut(2) {
    for elem in chunk.iter_mut() {
        *elem += count;
    }
    count += 1;
}
assert_eq!(v, &[3, 2, 2, 1, 1]);
```

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L1697).
