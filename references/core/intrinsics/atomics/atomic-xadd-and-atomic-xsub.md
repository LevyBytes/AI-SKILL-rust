# Atomic intrinsics: fetch-and-add with `atomic_xadd` and `atomic_xsub`

## `atomic_xadd`

```rust
pub const unsafe fn atomic_xadd<T: Copy, U: Copy, const ORD: AtomicOrdering>(
    dst: *mut T,
    src: U,
) -> T
```

`std::intrinsics::atomic_xadd`, also `core::intrinsics::atomic_xadd`. Nightly-only: `core_intrinsics`.

Adds to the current value, returning the previous value.
`T` must be an integer or pointer type.
`U` must be the same as `T` if that is an integer type, or `usize` if `T` is a pointer type.

The stabilized version of this intrinsic is available on the
[`atomic`](../../sync/atomic/atomic-module.md) types via the `fetch_add` method. For example, [`AtomicIsize::fetch_add`](../../sync/atomic/atomic-struct/atomic-integers/fetch-add.md#fetch_add).

## `atomic_xsub`

```rust
pub const unsafe fn atomic_xsub<T: Copy, U: Copy, const ORD: AtomicOrdering>(
    dst: *mut T,
    src: U,
) -> T
```

`std::intrinsics::atomic_xsub`, also `core::intrinsics::atomic_xsub`. Nightly-only: `core_intrinsics`.

Subtract from the current value, returning the previous value.
`T` must be an integer or pointer type.
`U` must be the same as `T` if that is an integer type, or `usize` if `T` is a pointer type.

The stabilized version of this intrinsic is available on the
[`atomic`](../../sync/atomic/atomic-module.md) types via the `fetch_sub` method. For example, [`AtomicIsize::fetch_sub`](../../sync/atomic/atomic-struct/atomic-integers/fetch-sub.md#fetch_sub).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L218).
