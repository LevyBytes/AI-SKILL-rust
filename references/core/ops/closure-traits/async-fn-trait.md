# `std::ops::AsyncFn` trait

```rust
#[must_use = "async closures are lazy and do nothing unless called"]
pub trait AsyncFn<Args: Tuple>: AsyncFnMut<Args>
```

`std::ops::AsyncFn`, also `core::ops::AsyncFn`. Stable since 1.85.0.

An async-aware version of the [`Fn`](fn-trait.md) trait.

All `async fn` and functions returning futures implement this trait.

## `async_call`

```rust
extern "rust-call" fn async_call(&self, args: Args) -> Self::CallRefFuture<'_>
```

Required. Nightly-only: `async_fn_traits`.

Call the `AsyncFn`, returning a future which may borrow from the called closure.

Source: [`async_function.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/async_function.rs#L11).
