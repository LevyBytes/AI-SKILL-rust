# Atomic intrinsics: compare and exchange with `atomic_cxchg` and `atomic_cxchgweak`

## `atomic_cxchg`

```rust
pub const unsafe fn atomic_cxchg<T: Copy, const ORD_SUCC: AtomicOrdering, const ORD_FAIL: AtomicOrdering>(
    dst: *mut T,
    old: T,
    src: T,
) -> (T, bool)
```

`std::intrinsics::atomic_cxchg`, also `core::intrinsics::atomic_cxchg`. Nightly-only: `core_intrinsics`.

Stores a value if the current value is the same as the `old` value.
`T` must be an integer or pointer type.

The stabilized version of this intrinsic is available on the
[`atomic`](../../sync/atomic/atomic-module.md) types via the `compare_exchange` method.
For example, [`AtomicBool::compare_exchange`](../../sync/atomic/atomic-struct/atomic-bool/compare-exchange.md).

## `atomic_cxchgweak`

```rust
pub const unsafe fn atomic_cxchgweak<T: Copy, const ORD_SUCC: AtomicOrdering, const ORD_FAIL: AtomicOrdering>(
    _dst: *mut T,
    _old: T,
    _src: T,
) -> (T, bool)
```

`std::intrinsics::atomic_cxchgweak`, also `core::intrinsics::atomic_cxchgweak`. Nightly-only: `core_intrinsics`.

Stores a value if the current value is the same as the `old` value.
`T` must be an integer or pointer type. The comparison may spuriously fail.

The stabilized version of this intrinsic is available on the
[`atomic`](../../sync/atomic/atomic-module.md) types via the `compare_exchange_weak` method.
For example, [`AtomicBool::compare_exchange_weak`](../../sync/atomic/atomic-struct/atomic-bool/compare-exchange-weak.md).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L126).
