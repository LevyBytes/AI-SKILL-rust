# Atomic intrinsics: `atomic_max`, `atomic_min`, `atomic_umax` and `atomic_umin`

## `atomic_max`

```rust
pub const unsafe fn atomic_max<T: Copy, const ORD: AtomicOrdering>(
    dst: *mut T,
    src: T,
) -> T
```

`std::intrinsics::atomic_max`, also `core::intrinsics::atomic_max`. Nightly-only: `core_intrinsics`.

Maximum with the current value using a signed comparison.
`T` must be a signed integer type.

The stabilized version of this intrinsic is available on the
[`atomic`](../../sync/atomic/atomic-module.md) signed integer types via the `fetch_max` method. For example, [`AtomicI32::fetch_max`](../../sync/atomic/atomic-struct/atomic-integers/fetch-max.md).

## `atomic_min`

```rust
pub const unsafe fn atomic_min<T: Copy, const ORD: AtomicOrdering>(
    dst: *mut T,
    src: T,
) -> T
```

`std::intrinsics::atomic_min`, also `core::intrinsics::atomic_min`. Nightly-only: `core_intrinsics`.

Minimum with the current value using a signed comparison.
`T` must be a signed integer type.

The stabilized version of this intrinsic is available on the
[`atomic`](../../sync/atomic/atomic-module.md) signed integer types via the `fetch_min` method. For example, [`AtomicI32::fetch_min`](../../sync/atomic/atomic-struct/atomic-integers/fetch-min.md).

## `atomic_umax`

```rust
pub const unsafe fn atomic_umax<T: Copy, const ORD: AtomicOrdering>(
    dst: *mut T,
    src: T,
) -> T
```

`std::intrinsics::atomic_umax`, also `core::intrinsics::atomic_umax`. Nightly-only: `core_intrinsics`.

Maximum with the current value using an unsigned comparison.
`T` must be an unsigned integer type.

The stabilized version of this intrinsic is available on the
[`atomic`](../../sync/atomic/atomic-module.md) unsigned integer types via the `fetch_max` method. For example, [`AtomicU32::fetch_max`](../../sync/atomic/atomic-struct/atomic-integers/fetch-max.md).

## `atomic_umin`

```rust
pub const unsafe fn atomic_umin<T: Copy, const ORD: AtomicOrdering>(
    dst: *mut T,
    src: T,
) -> T
```

`std::intrinsics::atomic_umin`, also `core::intrinsics::atomic_umin`. Nightly-only: `core_intrinsics`.

Minimum with the current value using an unsigned comparison.
`T` must be an unsigned integer type.

The stabilized version of this intrinsic is available on the
[`atomic`](../../sync/atomic/atomic-module.md) unsigned integer types via the `fetch_min` method. For example, [`AtomicU32::fetch_min`](../../sync/atomic/atomic-struct/atomic-integers/fetch-min.md).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L295).
