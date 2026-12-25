# `std::future`: `pending` and `Pending`

## `Pending` struct

```rust
#[must_use = "futures do nothing unless you `.await` or poll them"]
pub struct Pending<T> { /* private fields */ }
```

`std::future::Pending`, also `core::future::Pending`. Stable since 1.48.0.

Creates a future which never resolves, representing a computation that never
finishes.

This `struct` is created by [`pending()`](#pending). See its
documentation for more.

### Trait implementations

```rust
impl<T> Future for Pending<T>
impl<T> Debug for Pending<T>
impl<T> Clone for Pending<T>
```

## `pending`

```rust
pub fn pending<T>() -> Pending<T>
```

`std::future::pending`, also `core::future::pending`. Stable since 1.48.0.

Creates a future which never resolves, representing a computation that never
finishes.

### Examples

```rust,no_run
use std::future;

# async fn run() {
let future = future::pending();
let () = future.await;
unreachable!();
# }
```

Source: [`pending.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/future/pending.rs#L14).
