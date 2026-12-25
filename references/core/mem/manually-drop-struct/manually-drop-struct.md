# `std::mem::ManuallyDrop` struct

`std::mem::ManuallyDrop`, also `core::mem::ManuallyDrop`.

```rust
#[repr(transparent)]
pub struct ManuallyDrop<T: ?Sized> { /* private fields */ }
```

Stable since 1.20.0.

A wrapper to inhibit the compiler from automatically calling `T`’s
destructor. This wrapper is 0-cost.

`ManuallyDrop<T>` is guaranteed to have the same layout and bit validity as
`T`, and is subject to the same layout optimizations as `T`. As a
consequence, it has *no effect* on the assumptions that the compiler makes
about its contents. For example, initializing a `ManuallyDrop<&mut T>` with
[`mem::zeroed`](../zeroed-function.md) is undefined behavior. If you need to handle uninitialized
data, use [`MaybeUninit<T>`](../maybe-uninit-union/maybe-uninit-union.md) instead.

Note that accessing the value inside a `ManuallyDrop<T>` is safe. This means
that a `ManuallyDrop<T>` whose content has been dropped must not be exposed
through a public safe API. Correspondingly, `ManuallyDrop::drop` is unsafe.

Source: [`manually_drop.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/manually_drop.rs#L156).
