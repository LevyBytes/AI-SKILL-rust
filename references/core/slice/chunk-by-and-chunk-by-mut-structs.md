# `std::slice::ChunkBy` and `ChunkByMut` structs

## `ChunkBy` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct ChunkBy<'a, T: 'a, P> { /* private fields */ }
```

`std::slice::ChunkBy`, also `core::slice::ChunkBy`. Stable since 1.77.0.

An iterator over slice in (non-overlapping) chunks separated by a predicate.

This struct is created by the [`chunk_by`](../primitive-types/slice-type/chunks-and-windows/chunk-by-and-chunk-by-mut.md#chunk_by) method on [slices](../primitive-types/slice-type/slice-type.md).

### Trait implementations

```rust
impl<'a, T: 'a, P> Iterator for ChunkBy<'a, T, P> where P: FnMut(&T, &T) -> bool
impl<'a, T: 'a, P> DoubleEndedIterator for ChunkBy<'a, T, P> where P: FnMut(&T, &T) -> bool
impl<'a, T: 'a, P> FusedIterator for ChunkBy<'a, T, P> where P: FnMut(&T, &T) -> bool
impl<'a, T: 'a, P: Clone> Clone for ChunkBy<'a, T, P>
impl<'a, T: 'a + Debug, P> Debug for ChunkBy<'a, T, P>
```

## `ChunkByMut` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct ChunkByMut<'a, T: 'a, P> { /* private fields */ }
```

`std::slice::ChunkByMut`, also `core::slice::ChunkByMut`. Stable since 1.77.0.

An iterator over slice in (non-overlapping) mutable chunks separated
by a predicate.

This struct is created by the [`chunk_by_mut`](../primitive-types/slice-type/chunks-and-windows/chunk-by-and-chunk-by-mut.md#chunk_by_mut) method on [slices](../primitive-types/slice-type/slice-type.md).

### Trait implementations

```rust
impl<'a, T: 'a, P> Iterator for ChunkByMut<'a, T, P> where P: FnMut(&T, &T) -> bool
impl<'a, T: 'a, P> DoubleEndedIterator for ChunkByMut<'a, T, P> where P: FnMut(&T, &T) -> bool
impl<'a, T: 'a, P> FusedIterator for ChunkByMut<'a, T, P> where P: FnMut(&T, &T) -> bool
impl<'a, T: 'a + Debug, P> Debug for ChunkByMut<'a, T, P>
```

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/iter.rs#L3013).
