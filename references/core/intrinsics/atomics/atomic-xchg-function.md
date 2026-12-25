# `std::intrinsics::atomic_xchg`: atomic swap

```rust
pub const unsafe fn atomic_xchg<T: Copy, const ORD: AtomicOrdering>(
    dst: *mut T,
    src: T,
) -> T
```

`std::intrinsics::atomic_xchg`, also `core::intrinsics::atomic_xchg`. Nightly-only: `core_intrinsics`.

Stores the value at the specified memory location, returning the old value.
`T` must be an integer or pointer type.

The stabilized version of this intrinsic is available on the
[`atomic`](../../sync/atomic/atomic-module.md) types via the `swap` method. For example, [`AtomicBool::swap`](../../sync/atomic/atomic-struct/atomic-bool/swap.md).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L208).
