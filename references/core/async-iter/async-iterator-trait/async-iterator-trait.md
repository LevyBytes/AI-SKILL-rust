# `std::async_iter::AsyncIterator` trait and its `Item` type

## `std::async_iter::AsyncIterator` trait

```rust
#[must_use = "async iterators do nothing unless polled"]
pub trait AsyncIterator
```

`std::async_iter::AsyncIterator`, also `core::async_iter::AsyncIterator`.

Nightly-only: `async_iterator`.

A trait for dealing with asynchronous iterators.

This is the main async iterator trait. For more about the concept of async iterators
generally, please see the [module-level documentation](../async-iter-module.md). In particular, you
may want to know how to [implement `AsyncIterator`](../implementing-an-async-iterator.md#implementing-async-iterator).

## `Item`

```rust
type Item
```

Required. Nightly-only: `async_iterator`.

The type of items yielded by the async iterator.

Source: [`async_iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/async_iter/async_iter.rs#L17).
