# `std::iter::Scan` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Scan<I, St, F> { /* private fields */ }
```

`std::iter::Scan`, also `core::iter::Scan`. Stable since 1.0.0.

An iterator to maintain state while iterating another iterator.

This `struct` is created by the [`scan`](../iterator-trait/adapting/scan.md) method on [`Iterator`](../iterator-trait/iterator-trait-and-item.md). See its
documentation for more.

## Trait implementations

```rust
impl<I: Clone, St: Clone, F: Clone> Clone for Scan<I, St, F>
impl<I: Debug, St: Debug, F> Debug for Scan<I, St, F>
impl<B, I, St, F> Iterator for Scan<I, St, F> where I: Iterator, F: FnMut(&mut St, I::Item) -> Option<B>
```

Source: [`scan.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/scan.rs#L17).
