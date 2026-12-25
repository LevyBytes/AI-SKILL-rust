# `std::intrinsics::atomic_load`: atomic read

```rust
pub const unsafe fn atomic_load<T: Copy, const ORD: AtomicOrdering, const VOLATILE: bool>(
    src: *const T,
) -> T
```

`std::intrinsics::atomic_load`, also `core::intrinsics::atomic_load`. Nightly-only: `core_intrinsics`.

Loads the current value of the pointer.
`T` must be an integer or pointer type.

## Safety

* If `VOLATILE` is `true`, this is equivalent to [Atomic::load_volatile](../../sync/atomic/atomic-struct/atomic-integers/load-volatile.md).
  Refer to the documentation of that method for safety requirements.

* If `VOLATILE` is `false`, this is equivalent to [Atomic::from_ptr](../../sync/atomic/atomic-struct/atomic-integers/from-ptr.md#from_ptr) followed
  by [Atomic::load](../../sync/atomic/atomic-struct/atomic-integers/load.md#load). Refer to the documentation of [Atomic::from_ptr](../../sync/atomic/atomic-struct/atomic-integers/from-ptr.md#from_ptr) for safety requirements.

The stabilized version of this intrinsic is available on the
[`atomic`](../../sync/atomic/atomic-module.md) types via the `load` method. For example, [`AtomicBool::load`](../../sync/atomic/atomic-struct/atomic-bool/load-and-store.md#load).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L173).
