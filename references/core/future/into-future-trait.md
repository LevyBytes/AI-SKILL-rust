# `std::future::IntoFuture` trait with its `Output` and `IntoFuture` types

## `std::future::IntoFuture` trait

```rust
pub trait IntoFuture
```

`std::future::IntoFuture`, also `core::future::IntoFuture`.

Stable since 1.64.0.

Conversion into a `Future`.

By implementing `IntoFuture` for a type, you define how it will be
converted to a future.

### `.await` desugaring

The `.await` keyword desugars into a call to `IntoFuture::into_future`
first before polling the future to completion. `IntoFuture` is implemented
for all `T: Future` which means the `into_future` method will be available
on all futures.

```rust,no_run
use std::future::IntoFuture;

# async fn foo() {
let v = async { "meow" };
let mut fut = v.into_future();
assert_eq!("meow", fut.await);
# }
```

### Async builders

When implementing futures manually there will often be a choice between
implementing `Future` or `IntoFuture` for a type. Implementing `Future` is a
good choice in most cases. But implementing `IntoFuture` is most useful when
implementing "async builder" types, which allow their values to be modified
multiple times before being `.await`ed.

The full example is in [into-future-trait-example.rs](../../../assets/core/into-future-trait-example.rs), 46 lines.

### Usage in trait bounds

Using `IntoFuture` in trait bounds allows a function to be generic over both
`Future` and `IntoFuture`. This is convenient for users of the function, so
when they are using it they don't have to make an extra call to
`IntoFuture::into_future` to obtain an instance of `Future`:

```rust
use std::future::IntoFuture;

/// Converts the output of a future to a string.
async fn fut_to_string<Fut>(fut: Fut) -> String
where
    Fut: IntoFuture,
    Fut::Output: std::fmt::Debug,
{
    format!("{:?}", fut.await)
}
```

## `Output`

```rust
type Output
```

Required. Stable since 1.64.0.

The output that the future will produce on completion.

## `IntoFuture`

```rust
type IntoFuture: Future<Output = Self::Output>
```

Required. Stable since 1.64.0.

Which kind of future are we turning this into?

Source: [`into_future.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/future/into_future.rs#L108).
