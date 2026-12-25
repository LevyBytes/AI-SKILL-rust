# `AtomicPtr<T>`: the atomic raw pointer

```rust
pub type AtomicPtr<T> = Atomic<*mut T>;
```

`std::sync::atomic::AtomicPtr`, also `core::sync::atomic::AtomicPtr`. Stable since 1.0.0.

A raw pointer type which can be safely shared between threads.

This type has the same size and bit validity as a `*mut T`.

**Note**: This type is only available on platforms that support atomic
loads and stores of pointers. Its size depends on the target pointer's size.

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L436).
