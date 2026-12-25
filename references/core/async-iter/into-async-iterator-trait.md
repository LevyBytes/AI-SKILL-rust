# `std::async_iter::IntoAsyncIterator` trait

```rust
pub trait IntoAsyncIterator
```

`std::async_iter::IntoAsyncIterator`, also `core::async_iter::IntoAsyncIterator`. Nightly-only: `async_iterator`.

Converts something into an async iterator

## `Item`

```rust
type Item
```

Required. Nightly-only: `async_iterator`.

The type of the item yielded by the iterator

## `IntoAsyncIter`

```rust
type IntoAsyncIter: AsyncIterator<Item = Self::Item>
```

Required. Nightly-only: `async_iterator`.

The type of the resulting iterator

## `into_async_iter`

```rust
fn into_async_iter(self) -> Self::IntoAsyncIter
```

Required. Nightly-only: `async_iterator`.

Converts `self` into an async iterator

Source: [`async_iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/async_iter/async_iter.rs#L145).
