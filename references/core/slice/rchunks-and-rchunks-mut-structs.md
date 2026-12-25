# `std::slice::RChunks` and `RChunksMut` structs

## `RChunks` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct RChunks<'a, T: 'a> { /* private fields */ }
```

`std::slice::RChunks`, also `core::slice::RChunks`. Stable since 1.31.0.

An iterator over a slice in (non-overlapping) chunks (`chunk_size` elements at a
time), starting at the end of the slice.

When the slice len is not evenly divided by the chunk size, the last slice
of the iteration will be the remainder.

This struct is created by the [`rchunks`](../primitive-types/slice-type/chunks-and-windows/rchunks-and-rchunks-mut.md#rchunks) method on [slices](../primitive-types/slice-type/slice-type.md).

### Example

```rust
let slice = ['l', 'o', 'r', 'e', 'm'];
let mut iter = slice.rchunks(2);
assert_eq!(iter.next(), Some(&['e', 'm'][..]));
assert_eq!(iter.next(), Some(&['o', 'r'][..]));
assert_eq!(iter.next(), Some(&['l'][..]));
assert_eq!(iter.next(), None);
```

### Trait implementations

```rust
impl<'a, T: Debug + 'a> Debug for RChunks<'a, T>
impl<T> Clone for RChunks<'_, T>
impl<'a, T> Iterator for RChunks<'a, T>
impl<'a, T> DoubleEndedIterator for RChunks<'a, T>
impl<T> ExactSizeIterator for RChunks<'_, T>
impl<T> TrustedLen for RChunks<'_, T>
impl<T> FusedIterator for RChunks<'_, T>
```

## `RChunksMut` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct RChunksMut<'a, T: 'a> { /* private fields */ }
```

`std::slice::RChunksMut`, also `core::slice::RChunksMut`. Stable since 1.31.0.

An iterator over a slice in (non-overlapping) mutable chunks (`chunk_size`
elements at a time), starting at the end of the slice.

When the slice len is not evenly divided by the chunk size, the last slice
of the iteration will be the remainder.

This struct is created by the [`rchunks_mut`](../primitive-types/slice-type/chunks-and-windows/rchunks-and-rchunks-mut.md#rchunks_mut) method on [slices](../primitive-types/slice-type/slice-type.md).

### Example

```rust
let mut slice = ['l', 'o', 'r', 'e', 'm'];
let iter = slice.rchunks_mut(2);
```

### Trait implementations

```rust
impl<'a, T: Debug + 'a> Debug for RChunksMut<'a, T>
impl<'a, T> Iterator for RChunksMut<'a, T>
impl<'a, T> DoubleEndedIterator for RChunksMut<'a, T>
impl<T> ExactSizeIterator for RChunksMut<'_, T>
impl<T> TrustedLen for RChunksMut<'_, T>
impl<T> FusedIterator for RChunksMut<'_, T>
impl<T> Send for RChunksMut<'_, T> where T: Send
impl<T> Sync for RChunksMut<'_, T> where T: Sync
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/iter.rs#L2309).
