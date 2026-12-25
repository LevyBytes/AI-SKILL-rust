# `read_via_copy` and `write_via_move`: the intrinsics behind `ptr::read` and `ptr::write`

## `read_via_copy`

```rust
pub const unsafe fn read_via_copy<T>(ptr: *const T) -> T
```

`std::intrinsics::read_via_copy`, also `core::intrinsics::read_via_copy`. Nightly-only: `core_intrinsics`.

This is an implementation detail of [`crate::ptr::read`](../../ptr/read-function.md) and should
not be used anywhere else.  See its comments for why this exists.

This intrinsic can *only* be called where the pointer is a local without
projections (`read_via_copy(ptr)`, not `read_via_copy(*ptr)`) so that it
trivially obeys runtime-MIR rules about derefs in operands.

## `write_via_move`

```rust
pub const unsafe fn write_via_move<T>(ptr: *mut T, value: T)
```

`std::intrinsics::write_via_move`, also `core::intrinsics::write_via_move`. Nightly-only: `core_intrinsics`.

This is an implementation detail of [`crate::ptr::write`](../../ptr/write-function.md) and should
not be used anywhere else.  See its comments for why this exists.

This intrinsic can *only* be called where the pointer is a local without
projections (`write_via_move(ptr, x)`, not `write_via_move(*ptr, x)`) so
that it trivially obeys runtime-MIR rules about derefs in operands.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L2319).
