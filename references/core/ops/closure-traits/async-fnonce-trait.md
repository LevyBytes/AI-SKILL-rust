# `std::ops::AsyncFnOnce` trait

```rust
#[must_use = "async closures are lazy and do nothing unless called"]
pub trait AsyncFnOnce<Args: Tuple>
```

`std::ops::AsyncFnOnce`, also `core::ops::AsyncFnOnce`. Stable since 1.85.0.

An async-aware version of the [`FnOnce`](fn-once-trait.md) trait.

All `async fn` and functions returning futures implement this trait.

## `CallOnceFuture`

```rust
type CallOnceFuture: Future<Output = Self::Output>
```

Required. Nightly-only: `async_fn_traits`.

Future returned by [`AsyncFnOnce::async_call_once`](#async_call_once).

## `Output`

```rust
type Output
```

Required. Nightly-only: `async_fn_traits`.

Output type of the called closure's future.

## `async_call_once`

```rust
extern "rust-call" fn async_call_once(self, args: Args) -> Self::CallOnceFuture
```

Required. Nightly-only: `async_fn_traits`.

Call the `AsyncFnOnce`, returning a future which may move out of the called closure.

Source: [`async_function.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/async_function.rs#L44).
