# `std::ops::AsyncFnMut` trait

```rust
#[must_use = "async closures are lazy and do nothing unless called"]
pub trait AsyncFnMut<Args: Tuple>: AsyncFnOnce<Args>
```

`std::ops::AsyncFnMut`, also `core::ops::AsyncFnMut`. Stable since 1.85.0.

An async-aware version of the [`FnMut`](fn-mut-trait.md) trait.

All `async fn` and functions returning futures implement this trait.

## `CallRefFuture`

```rust
type CallRefFuture<'a>: Future<Output = Self::Output>
where
    Self: 'a,
```

Required. Nightly-only: `async_fn_traits`.

Future returned by [`AsyncFnMut::async_call_mut`](#async_call_mut) and [`AsyncFn::async_call`](async-fn-trait.md#async_call).

## `async_call_mut`

```rust
extern "rust-call" fn async_call_mut(&mut self, args: Args) -> Self::CallRefFuture<'_>
```

Required. Nightly-only: `async_fn_traits`.

Call the `AsyncFnMut`, returning a future which may borrow from the called closure.

Source: [`async_function.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/async_function.rs#L24).
