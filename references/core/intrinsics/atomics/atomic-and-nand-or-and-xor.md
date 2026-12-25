# Atomic intrinsics: bitwise updates with `atomic_and`, `atomic_nand`, `atomic_or` and `atomic_xor`

## `atomic_and`

```rust
pub const unsafe fn atomic_and<T: Copy, U: Copy, const ORD: AtomicOrdering>(
    dst: *mut T,
    src: U,
) -> T
```

`std::intrinsics::atomic_and`, also `core::intrinsics::atomic_and`. Nightly-only: `core_intrinsics`.

Bitwise and with the current value, returning the previous value.
`T` must be an integer or pointer type.
`U` must be the same as `T` if that is an integer type, or `usize` if `T` is a pointer type.

The stabilized version of this intrinsic is available on the
[`atomic`](../../sync/atomic/atomic-module.md) types via the `fetch_and` method. For example, [`AtomicBool::fetch_and`](../../sync/atomic/atomic-struct/atomic-bool/fetch-and-and-fetch-nand.md#fetch_and).

## `atomic_nand`

```rust
pub const unsafe fn atomic_nand<T: Copy, U: Copy, const ORD: AtomicOrdering>(
    dst: *mut T,
    src: U,
) -> T
```

`std::intrinsics::atomic_nand`, also `core::intrinsics::atomic_nand`. Nightly-only: `core_intrinsics`.

Bitwise nand with the current value, returning the previous value.
`T` must be an integer or pointer type.
`U` must be the same as `T` if that is an integer type, or `usize` if `T` is a pointer type.

The stabilized version of this intrinsic is available on the
[`AtomicBool`](../../sync/atomic/atomic-bool-alias.md) type via the `fetch_nand` method. For example, [`AtomicBool::fetch_nand`](../../sync/atomic/atomic-struct/atomic-bool/fetch-and-and-fetch-nand.md#fetch_nand).

## `atomic_or`

```rust
pub const unsafe fn atomic_or<T: Copy, U: Copy, const ORD: AtomicOrdering>(
    dst: *mut T,
    src: U,
) -> T
```

`std::intrinsics::atomic_or`, also `core::intrinsics::atomic_or`. Nightly-only: `core_intrinsics`.

Bitwise or with the current value, returning the previous value.
`T` must be an integer or pointer type.
`U` must be the same as `T` if that is an integer type, or `usize` if `T` is a pointer type.

The stabilized version of this intrinsic is available on the
[`atomic`](../../sync/atomic/atomic-module.md) types via the `fetch_or` method. For example, [`AtomicBool::fetch_or`](../../sync/atomic/atomic-struct/atomic-bool/fetch-or-and-fetch-xor.md#fetch_or).

## `atomic_xor`

```rust
pub const unsafe fn atomic_xor<T: Copy, U: Copy, const ORD: AtomicOrdering>(
    dst: *mut T,
    src: U,
) -> T
```

`std::intrinsics::atomic_xor`, also `core::intrinsics::atomic_xor`. Nightly-only: `core_intrinsics`.

Bitwise xor with the current value, returning the previous value.
`T` must be an integer or pointer type.
`U` must be the same as `T` if that is an integer type, or `usize` if `T` is a pointer type.

The stabilized version of this intrinsic is available on the
[`atomic`](../../sync/atomic/atomic-module.md) types via the `fetch_xor` method. For example, [`AtomicBool::fetch_xor`](../../sync/atomic/atomic-struct/atomic-bool/fetch-or-and-fetch-xor.md#fetch_xor).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L244).
