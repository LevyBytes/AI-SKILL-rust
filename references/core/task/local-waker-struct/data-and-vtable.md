# `LocalWaker`: `data` and `vtable`

## `data`

```rust
#[must_use]
pub fn data(&self) -> *const ()
```

`impl LocalWaker`. Nightly-only: `local_waker`.

Gets the `data` pointer used to create this `LocalWaker`.

## `vtable`

```rust
#[must_use]
pub fn vtable(&self) -> &'static RawWakerVTable
```

`impl LocalWaker`. Nightly-only: `local_waker`.

Gets the `vtable` pointer used to create this `LocalWaker`.

Source: [`wake.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/task/wake.rs#L894).
