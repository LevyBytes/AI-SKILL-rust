# `IntoFuture`: `into_future`

```rust
fn into_future(self) -> Self::IntoFuture
```

Required. Stable since 1.64.0.

Creates a future from a value.

## Examples

Basic usage:

```rust,no_run
use std::future::IntoFuture;

# async fn foo() {
let v = async { "meow" };
let mut fut = v.into_future();
assert_eq!("meow", fut.await);
# }
```

Source: [`into_future.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/future/into_future.rs#L134).
