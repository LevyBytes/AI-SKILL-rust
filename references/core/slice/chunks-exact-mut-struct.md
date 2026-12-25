# `std::slice::ChunksExactMut` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct ChunksExactMut<'a, T: 'a> { /* private fields */ }
```

`std::slice::ChunksExactMut`, also `core::slice::ChunksExactMut`. Stable since 1.31.0.

An iterator over a slice in (non-overlapping) mutable chunks (`chunk_size`
elements at a time), starting at the beginning of the slice.

When the slice len is not evenly divided by the chunk size, the last up to
`chunk_size-1` elements will be omitted but can be retrieved from the
[`into_remainder`](#into_remainder) function from the iterator.

This struct is created by the [`chunks_exact_mut`](../primitive-types/slice-type/chunks-and-windows/chunks-exact-and-chunks-exact-mut.md#chunks_exact_mut) method on [slices](../primitive-types/slice-type/slice-type.md).

## Example

```rust
let mut slice = ['l', 'o', 'r', 'e', 'm'];
let iter = slice.chunks_exact_mut(2);
```

## `into_remainder`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn into_remainder(self) -> &'a mut [T]
```

`impl<'a, T> ChunksExactMut<'a, T>`. Stable since 1.31.0.

[The part of the slice that the iterator leaves out](chunks-exact-struct.md#remainder).

## Trait implementations

```rust
impl<'a, T: Debug + 'a> Debug for ChunksExactMut<'a, T>
impl<'a, T> Iterator for ChunksExactMut<'a, T>
impl<'a, T> DoubleEndedIterator for ChunksExactMut<'a, T>
impl<T> ExactSizeIterator for ChunksExactMut<'_, T>
impl<T> TrustedLen for ChunksExactMut<'_, T>
impl<T> FusedIterator for ChunksExactMut<'_, T>
impl<T> Send for ChunksExactMut<'_, T> where T: Send
impl<T> Sync for ChunksExactMut<'_, T> where T: Sync
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/iter.rs#L2011).
