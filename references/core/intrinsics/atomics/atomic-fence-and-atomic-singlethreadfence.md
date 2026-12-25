# Atomic intrinsics: fences with `atomic_fence` and `atomic_singlethreadfence`

## `atomic_fence`

```rust
pub const unsafe fn atomic_fence<const ORD: AtomicOrdering>()
```

`std::intrinsics::atomic_fence`, also `core::intrinsics::atomic_fence`. Nightly-only: `core_intrinsics`.

An atomic fence.

The stabilized version of this intrinsic is available in
[`atomic::fence`](../../sync/atomic/fence-function.md).

## `atomic_singlethreadfence`

```rust
pub const unsafe fn atomic_singlethreadfence<const ORD: AtomicOrdering>()
```

`std::intrinsics::atomic_singlethreadfence`, also `core::intrinsics::atomic_singlethreadfence`. Nightly-only: `core_intrinsics`.

An atomic fence for synchronization within a single thread.

The stabilized version of this intrinsic is available in
[`atomic::compiler_fence`](../../sync/atomic/compiler-fence-function.md).

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L330).
