# Alignment intrinsics: `align_of` and `align_of_val`

## `align_of`

```rust
pub const fn align_of<T>() -> usize
```

`std::intrinsics::align_of`, also `core::intrinsics::align_of`. Nightly-only: `core_intrinsics`.

The minimum alignment of a type.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

[Can only be called at compile time, unlike most intrinsics](needs-drop-function.md).

The stabilized version of this intrinsic is [`core::mem::align_of`](../../mem/align-of-and-align-of-val.md#align_of).

## `align_of_val`

```rust
pub const unsafe fn align_of_val<T: ?Sized>(ptr: *const T) -> usize
```

`std::intrinsics::align_of_val`, also `core::intrinsics::align_of_val`. Nightly-only: `core_intrinsics`.

The required alignment of the referenced value.

The stabilized version of this intrinsic is [`core::mem::align_of_val`](../../mem/align-of-and-align-of-val.md#align_of_val).

### Safety

See [`crate::mem::align_of_val_raw`](../../mem/align-of-val-raw-function.md) for safety conditions.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L2910).
