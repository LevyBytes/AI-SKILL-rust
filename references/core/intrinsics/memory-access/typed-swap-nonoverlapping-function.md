# `std::intrinsics::typed_swap_nonoverlapping`: swapping two values

```rust
pub const unsafe fn typed_swap_nonoverlapping<T>(x: *mut T, y: *mut T)
```

`std::intrinsics::typed_swap_nonoverlapping`, also `core::intrinsics::typed_swap_nonoverlapping`. Nightly-only: `core_intrinsics`.

Non-overlapping *typed* swap of a single value.

The codegen backends will replace this with a better implementation when
`T` is a simple type that can be loaded and stored as an immediate.

The stabilized form of this intrinsic is [`crate::mem::swap`](../../mem/swap-function.md).

## Safety

Behavior is undefined if any of the following conditions are violated:

* Both `x` and `y` must be [valid](../../ptr/ptr-module-validity-and-alignment.md#safety) for both reads and writes.

* Both `x` and `y` must be properly aligned.

* The region of memory beginning at `x` must *not* overlap with the region of memory
  beginning at `y`.

* The memory pointed by `x` and `y` must both contain values of type `T`.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L2682).
