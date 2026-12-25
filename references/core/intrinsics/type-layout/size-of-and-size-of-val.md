# Size intrinsics: `size_of` and `size_of_val`

## `size_of`

```rust
pub const fn size_of<T>() -> usize
```

`std::intrinsics::size_of`, also `core::intrinsics::size_of`. Nightly-only: `core_intrinsics`.

The size of a type in bytes.

[Safe to call, unlike most intrinsics](../abort-breakpoint-and-catch-unwind.md#abort).

More specifically, this is the offset in bytes between successive
items of the same type, including alignment padding.

[Can only be called at compile time, unlike most intrinsics](needs-drop-function.md).

The stabilized version of this intrinsic is [`core::mem::size_of`](../../mem/size-of-function.md).

## `size_of_val`

```rust
pub const unsafe fn size_of_val<T: ?Sized>(ptr: *const T) -> usize
```

`std::intrinsics::size_of_val`, also `core::intrinsics::size_of_val`. Nightly-only: `core_intrinsics`.

The size of the referenced value in bytes.

The stabilized version of this intrinsic is [`core::mem::size_of_val`](../../mem/size-of-val-function.md).

### Safety

See [`crate::mem::size_of_val_raw`](../../mem/size-of-val-raw-function.md) for safety conditions.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L2890).
