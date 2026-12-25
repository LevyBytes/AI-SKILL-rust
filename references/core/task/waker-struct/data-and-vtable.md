# `Waker`: `data` and `vtable`

## `data`

```rust
#[must_use]
pub fn data(&self) -> *const ()
```

`impl Waker`. Stable since 1.83.0.

Gets the `data` pointer used to create this `Waker`.

## `vtable`

```rust
#[must_use]
pub fn vtable(&self) -> &'static RawWakerVTable
```

`impl Waker`. Stable since 1.83.0.

Gets the `vtable` pointer used to create this `Waker`.

Source: [`wake.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/task/wake.rs#L577).
