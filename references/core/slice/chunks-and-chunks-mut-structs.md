# `std::slice::Chunks` and `ChunksMut` structs

## `Chunks` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Chunks<'a, T: 'a> { /* private fields */ }
```

`std::slice::Chunks`, also `core::slice::Chunks`. Stable since 1.0.0.

An iterator over a slice in (non-overlapping) chunks (`chunk_size` elements at a
time), starting at the beginning of the slice.

When the slice len is not evenly divided by the chunk size, the last slice
of the iteration will be the remainder.

This struct is created by the [`chunks`](../primitive-types/slice-type/chunks-and-windows/chunks-and-chunks-mut.md#chunks) method on [slices](../primitive-types/slice-type/slice-type.md).

### Example

```rust
let slice = ['l', 'o', 'r', 'e', 'm'];
let mut iter = slice.chunks(2);
assert_eq!(iter.next(), Some(&['l', 'o'][..]));
assert_eq!(iter.next(), Some(&['r', 'e'][..]));
assert_eq!(iter.next(), Some(&['m'][..]));
assert_eq!(iter.next(), None);
```

### Trait implementations

```rust
impl<'a, T: Debug + 'a> Debug for Chunks<'a, T>
impl<T> Clone for Chunks<'_, T>
impl<'a, T> Iterator for Chunks<'a, T>
impl<'a, T> DoubleEndedIterator for Chunks<'a, T>
impl<T> ExactSizeIterator for Chunks<'_, T>
impl<T> TrustedLen for Chunks<'_, T>
impl<T> FusedIterator for Chunks<'_, T>
```

## `ChunksMut` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct ChunksMut<'a, T: 'a> { /* private fields */ }
```

`std::slice::ChunksMut`, also `core::slice::ChunksMut`. Stable since 1.0.0.

An iterator over a slice in (non-overlapping) mutable chunks (`chunk_size`
elements at a time), starting at the beginning of the slice.

When the slice len is not evenly divided by the chunk size, the last slice
of the iteration will be the remainder.

This struct is created by the [`chunks_mut`](../primitive-types/slice-type/chunks-and-windows/chunks-and-chunks-mut.md#chunks_mut) method on [slices](../primitive-types/slice-type/slice-type.md).

### Example

```rust
let mut slice = ['l', 'o', 'r', 'e', 'm'];
let iter = slice.chunks_mut(2);
```

### Trait implementations

```rust
impl<'a, T: Debug + 'a> Debug for ChunksMut<'a, T>
impl<'a, T> Iterator for ChunksMut<'a, T>
impl<'a, T> DoubleEndedIterator for ChunksMut<'a, T>
impl<T> ExactSizeIterator for ChunksMut<'_, T>
impl<T> TrustedLen for ChunksMut<'_, T>
impl<T> FusedIterator for ChunksMut<'_, T>
impl<T> Send for ChunksMut<'_, T> where T: Send
impl<T> Sync for ChunksMut<'_, T> where T: Sync
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/iter.rs#L1478).
