# `std::intrinsics::atomic_store`: atomic write

```rust
pub const unsafe fn atomic_store<T: Copy, const ORD: AtomicOrdering, const VOLATILE: bool>(
    dst: *mut T,
    val: T,
)
```

`std::intrinsics::atomic_store`, also `core::intrinsics::atomic_store`. Nightly-only: `core_intrinsics`.

Stores the value at the specified memory location.
`T` must be an integer or pointer type.

## Safety

* If `VOLATILE` is `true`, this is equivalent to [Atomic::store_volatile](../../sync/atomic/atomic-struct/atomic-integers/store-volatile.md).
  Refer to the documentation of that method for safety requirements.

* If `VOLATILE` is `false`, this is equivalent to [Atomic::from_ptr](../../sync/atomic/atomic-struct/atomic-integers/from-ptr.md#from_ptr) followed
  by [Atomic::store](../../sync/atomic/atomic-struct/atomic-integers/store.md#store). Refer to the documentation of [Atomic::from_ptr](../../sync/atomic/atomic-struct/atomic-integers/from-ptr.md#from_ptr) for safety requirements.

The stabilized version of this intrinsic is available on the
[`atomic`](../../sync/atomic/atomic-module.md) types via the `store` method. For example, [`AtomicBool::store`](../../sync/atomic/atomic-struct/atomic-bool/load-and-store.md#store).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L196).
