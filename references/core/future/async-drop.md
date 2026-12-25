# `std::future`: `AsyncDrop` and `async_drop_in_place`

## `AsyncDrop` trait

```rust
pub trait AsyncDrop
```

`std::future::AsyncDrop`, also `core::future::AsyncDrop`. Nightly-only: `async_drop`.

Async version of Drop trait.

When a value is no longer needed, Rust will run a "destructor" on that value.
The most common way that a value is no longer needed is when it goes out of
scope. Destructors may still run in other circumstances, but we're going to
focus on scope for the examples here. To learn about some of those other cases,
please see [the reference](../../language/type-system/destructors/destructors.md) section on destructors.

### `Copy` and ([`Drop`](../ops/drop-trait/drop-trait.md)|`AsyncDrop`) are exclusive

You cannot implement both [`Copy`](../marker/copy-trait/copy-trait.md) and ([`Drop`](../ops/drop-trait/drop-trait.md)|`AsyncDrop`) on the same type. Types that
are `Copy` get implicitly duplicated by the compiler, making it very
hard to predict when, and how often destructors will be executed. As such,
these types cannot have destructors.

### `drop`

```rust
async fn drop(self: Pin<&mut Self>)
```

Required. Nightly-only: `async_drop`.

Executes the async destructor for this type.

This method is called implicitly when the value goes out of scope,
and cannot be called explicitly.

When this method has been called, `self` has not yet been deallocated.
That only happens after the method is over.

## `async_drop_in_place`

```rust
pub async unsafe fn async_drop_in_place<T: ?Sized>(_to_drop: &mut T)
```

`std::future::async_drop_in_place`, also `core::future::async_drop_in_place`. Nightly-only: `async_drop`.

Async drop.

### Safety

The pointer `_to_drop` must be valid for both reads and writes,
not only for the duration of this function call,
but also until the returned future has completed.
See [ptr::drop_in_place](../ptr/drop-in-place-function.md) for additional safety concerns.

Source: [`async_drop.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/future/async_drop.rs#L29).
