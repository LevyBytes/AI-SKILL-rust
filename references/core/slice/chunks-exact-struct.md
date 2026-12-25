# `std::slice::ChunksExact` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct ChunksExact<'a, T: 'a> { /* private fields */ }
```

`std::slice::ChunksExact`, also `core::slice::ChunksExact`. Stable since 1.31.0.

An iterator over a slice in (non-overlapping) chunks (`chunk_size` elements at a
time), starting at the beginning of the slice.

When the slice len is not evenly divided by the chunk size, the last
up to `chunk_size-1` elements will be omitted but can be retrieved from
the [`remainder`](#remainder) function from the iterator.

This struct is created by the [`chunks_exact`](../primitive-types/slice-type/chunks-and-windows/chunks-exact-and-chunks-exact-mut.md#chunks_exact) method on [slices](../primitive-types/slice-type/slice-type.md).

## Example

```rust
let slice = ['l', 'o', 'r', 'e', 'm'];
let mut iter = slice.chunks_exact(2);
assert_eq!(iter.next(), Some(&['l', 'o'][..]));
assert_eq!(iter.next(), Some(&['r', 'e'][..]));
assert_eq!(iter.next(), None);
```

## `remainder`

```rust
#[must_use]
pub fn remainder(&self) -> &'a [T]
```

`impl<'a, T> ChunksExact<'a, T>`. Stable since 1.31.0.

Returns the remainder of the original slice that is not going to be
returned by the iterator. The returned slice has at most `chunk_size-1`
elements.

### Example

```rust
let slice = ['l', 'o', 'r', 'e', 'm'];
let mut iter = slice.chunks_exact(2);
assert_eq!(iter.remainder(), &['m'][..]);
assert_eq!(iter.next(), Some(&['l', 'o'][..]));
assert_eq!(iter.remainder(), &['m'][..]);
assert_eq!(iter.next(), Some(&['r', 'e'][..]));
assert_eq!(iter.remainder(), &['m'][..]);
assert_eq!(iter.next(), None);
assert_eq!(iter.remainder(), &['m'][..]);
```

## Trait implementations

```rust
impl<'a, T: Debug + 'a> Debug for ChunksExact<'a, T>
impl<T> Clone for ChunksExact<'_, T>
impl<'a, T> Iterator for ChunksExact<'a, T>
impl<'a, T> DoubleEndedIterator for ChunksExact<'a, T>
impl<T> ExactSizeIterator for ChunksExact<'_, T>
impl<T> TrustedLen for ChunksExact<'_, T>
impl<T> FusedIterator for ChunksExact<'_, T>
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/iter.rs#L1841).
