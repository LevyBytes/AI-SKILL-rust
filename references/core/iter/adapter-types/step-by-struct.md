# `std::iter::StepBy` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct StepBy<I> { /* private fields */ }
```

`std::iter::StepBy`, also `core::iter::StepBy`. Stable since 1.28.0.

An iterator for stepping iterators by a custom amount.

This `struct` is created by the [`step_by`](../iterator-trait/adapting/step-by.md) method on [`Iterator`](../iterator-trait/iterator-trait-and-item.md). See
its documentation for more.

## Trait implementations

```rust
impl<I: Clone> Clone for StepBy<I>
impl<I: Debug> Debug for StepBy<I>
impl<I> Iterator for StepBy<I> where I: Iterator
impl<I> DoubleEndedIterator for StepBy<I> where I: DoubleEndedIterator + ExactSizeIterator
impl<I> ExactSizeIterator for StepBy<I> where I: ExactSizeIterator
impl<I> FusedIterator for StepBy<I> where I: FusedIterator
impl<I> TrustedLen for StepBy<I> where I: Iterator + TrustedRandomAccess
```

Source: [`step_by.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/adapters/step_by.rs#L17).
