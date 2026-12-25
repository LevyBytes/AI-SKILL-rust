# `std::iter::Iterator` trait and its `Item` type

## `std::iter::Iterator` trait

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub trait Iterator
```

`std::iter::Iterator`, also `core::iter::Iterator`.

Stable since 1.0.0; const is nightly-only: `const_iter`.

A trait for dealing with iterators.

This is the main iterator trait. For more about the concept of iterators
generally, please see the [module-level documentation](../iter-module-and-organization.md). In particular, you
may want to know how to [implement `Iterator`](../iterator-trait-and-implementing-one.md#implementing-iterator).

### Implementation for `&mut I`

```rust
impl<I: Iterator + ?Sized> Iterator for &mut I
```

Stable since 1.0.0.

Implements `Iterator` for mutable references to iterators, such as those produced by [`Iterator::by_ref`](advancing/by-ref.md).

This implementation passes all method calls on to the original iterator.

## `Item`

```rust
type Item
```

Required. Stable since 1.0.0; const is nightly-only: `const_iter`.

The type of the elements being iterated over.

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L42).
