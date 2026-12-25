# `std::async_iter`: `from_iter` and `FromIter`

## `FromIter` struct

```rust
pub struct FromIter<I> { /* private fields */ }
```

`std::async_iter::FromIter`, also `core::async_iter::FromIter`. Nightly-only: `async_iter_from_iter`.

An async iterator that was created from iterator.

This async iterator is created by the `from_iter` function.
See it documentation for more.

### Trait implementations

```rust
impl<I: Clone> Clone for FromIter<I>
impl<I: Debug> Debug for FromIter<I>
impl<I> Unpin for FromIter<I>
impl<I: Iterator> AsyncIterator for FromIter<I>
```

## `from_iter`

```rust
pub fn from_iter<I: IntoIterator>(iter: I) -> FromIter<I::IntoIter>
```

`std::async_iter::from_iter`, also `core::async_iter::from_iter`. Nightly-only: `async_iter_from_iter`.

Converts an iterator into an async iterator.

Source: [`from_iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/async_iter/from_iter.rs#L13).
