# `std::slice::RChunksExact` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct RChunksExact<'a, T: 'a> { /* private fields */ }
```

`std::slice::RChunksExact`, also `core::slice::RChunksExact`. Stable since 1.31.0.

An iterator over a slice in (non-overlapping) chunks (`chunk_size` elements at a
time), starting at the end of the slice.

When the slice len is not evenly divided by the chunk size, the last
up to `chunk_size-1` elements will be omitted but can be retrieved from
the [`remainder`](#remainder) function from the iterator.

This struct is created by the [`rchunks_exact`](../primitive-types/slice-type/chunks-and-windows/rchunks-exact-and-rchunks-exact-mut.md#rchunks_exact) method on [slices](../primitive-types/slice-type/slice-type.md).

## Example

```rust
let slice = ['l', 'o', 'r', 'e', 'm'];
let mut iter = slice.rchunks_exact(2);
assert_eq!(iter.next(), Some(&['e', 'm'][..]));
assert_eq!(iter.next(), Some(&['o', 'r'][..]));
assert_eq!(iter.next(), None);
```

## `remainder`

```rust
#[must_use]
pub fn remainder(&self) -> &'a [T]
```

`impl<'a, T> RChunksExact<'a, T>`. Stable since 1.31.0; const is nightly-only: `const_slice_make_iter`.

[The part of the slice that the iterator leaves out](chunks-exact-struct.md#remainder).

### Example

```rust
let slice = ['l', 'o', 'r', 'e', 'm'];
let mut iter = slice.rchunks_exact(2);
assert_eq!(iter.remainder(), &['l'][..]);
assert_eq!(iter.next(), Some(&['e', 'm'][..]));
assert_eq!(iter.remainder(), &['l'][..]);
assert_eq!(iter.next(), Some(&['o', 'r'][..]));
assert_eq!(iter.remainder(), &['l'][..]);
assert_eq!(iter.next(), None);
assert_eq!(iter.remainder(), &['l'][..]);
```

## Trait implementations

```rust
impl<'a, T: Debug + 'a> Debug for RChunksExact<'a, T>
impl<'a, T> Clone for RChunksExact<'a, T>
impl<'a, T> Iterator for RChunksExact<'a, T>
impl<'a, T> DoubleEndedIterator for RChunksExact<'a, T>
impl<'a, T> ExactSizeIterator for RChunksExact<'a, T>
impl<T> TrustedLen for RChunksExact<'_, T>
impl<T> FusedIterator for RChunksExact<'_, T>
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/iter.rs#L2651).
