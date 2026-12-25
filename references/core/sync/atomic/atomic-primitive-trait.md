# `std::sync::atomic::AtomicPrimitive` trait

```rust
pub unsafe trait AtomicPrimitive: Sized + Copy
```

`std::sync::atomic::AtomicPrimitive`, also `core::sync::atomic::AtomicPrimitive`. Nightly-only: `atomic_internals`.

A marker trait for primitive types which can be modified atomically.

This is an implementation detail for [`Atomic<T>`](atomic-struct/atomic-struct.md) which may disappear or be replaced at any time.

## `Storage`

```rust
type Storage: Sized
```

Required. Nightly-only: `atomic_internals`.

Temporary implementation detail.

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L291).
