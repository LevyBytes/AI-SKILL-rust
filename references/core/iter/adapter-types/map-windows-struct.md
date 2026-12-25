# `std::iter::MapWindows` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct MapWindows<I: Iterator, F, const N: usize> { /* private fields */ }
```

`std::iter::MapWindows`, also `core::iter::MapWindows`. Nightly-only: `iter_map_windows`.

An iterator over the mapped windows of another iterator.

This `struct` is created by the [`Iterator::map_windows`](../iterator-trait/adapting/map-windows.md). See its
documentation for more information.

## Trait implementations

```rust
impl<I, F, R, const N: usize> Iterator for MapWindows<I, F, N> where I: Iterator, F: FnMut(&[I::Item; N]) -> R
impl<I, F, R, const N: usize> FusedIterator for MapWindows<I, F, N> where I: FusedIterator, F: FnMut(&[I::Item; N]) -> R
impl<I, F, R, const N: usize> ExactSizeIterator for MapWindows<I, F, N> where I: ExactSizeIterator, F: FnMut(&[I::Item; N]) -> R
impl<I: Iterator + Debug, F, const N: usize> Debug for MapWindows<I, F, N>
impl<I, F, const N: usize> Clone for MapWindows<I, F, N> where I: Iterator + Clone, F: Clone, I::Item: Clone
```

Source: [`map_windows.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/map_windows.rs#L11).
