# `std::future`: `ready` and `Ready`

## `Ready` struct

```rust
#[must_use = "futures do nothing unless you `.await` or poll them"]
pub struct Ready<T>(/* private fields */);
```

`std::future::Ready`, also `core::future::Ready`. Stable since 1.48.0.

A future that is immediately ready with a value.

This `struct` is created by [`ready()`](#ready). See its
documentation for more.

### `into_inner`

```rust
#[must_use]
pub fn into_inner(self) -> T
```

`impl<T> Ready<T>`. Stable since 1.82.0.

Consumes the `Ready`, returning the wrapped value.

#### Panics

Will panic if this [`Ready`](#ready) was already polled to completion.

#### Examples

```rust
use std::future;

let a = future::ready(1);
assert_eq!(a.into_inner(), 1);
```

### Trait implementations

```rust
impl<T: Debug> Debug for Ready<T>
impl<T: Clone> Clone for Ready<T>
impl<T> Unpin for Ready<T>
impl<T> Future for Ready<T>
```

## `ready`

```rust
pub fn ready<T>(t: T) -> Ready<T>
```

`std::future::ready`, also `core::future::ready`. Stable since 1.48.0.

Creates a future that is immediately ready with a value.

Futures created through this function are functionally similar to those
created through `async {}`. The main difference is that futures created
through this function are named and implement `Unpin`.

### Examples

```rust
use std::future;

# async fn run() {
let a = future::ready(1);
assert_eq!(a.await, 1);
# }
```

Source: [`ready.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/future/ready.rs#L12).
