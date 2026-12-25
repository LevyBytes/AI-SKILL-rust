# Type validity guards: `assert_inhabited`, `assert_zero_valid` and `assert_mem_uninitialized_valid`

## `assert_inhabited`

```rust
pub const fn assert_inhabited<T>()
```

`std::intrinsics::assert_inhabited`, also `core::intrinsics::assert_inhabited`. Nightly-only: `core_intrinsics`.

A guard for unsafe functions that cannot ever be executed if `T` is uninhabited:
This will statically either panic, or do nothing. It does not *guarantee* to ever panic,
and should only be called if an assertion failure will imply language UB in the following code.

This intrinsic does not have a stable counterpart.

## `assert_zero_valid`

```rust
pub const fn assert_zero_valid<T>()
```

`std::intrinsics::assert_zero_valid`, also `core::intrinsics::assert_zero_valid`. Nightly-only: `core_intrinsics`.

A guard for unsafe functions that cannot ever be executed if `T` does not permit
zero-initialization: This will statically either panic, or do nothing. It does not *guarantee*
to ever panic, and should only be called if an assertion failure will imply language UB in the
following code.

This intrinsic does not have a stable counterpart.

## `assert_mem_uninitialized_valid`

```rust
pub const fn assert_mem_uninitialized_valid<T>()
```

`std::intrinsics::assert_mem_uninitialized_valid`, also `core::intrinsics::assert_mem_uninitialized_valid`. Nightly-only: `core_intrinsics`.

A guard for `std::mem::uninitialized`. This will statically either panic, or do nothing. It does
not *guarantee* to ever panic, and should only be called if an assertion failure will imply
language UB in the following code.

This intrinsic does not have a stable counterpart.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L581).
