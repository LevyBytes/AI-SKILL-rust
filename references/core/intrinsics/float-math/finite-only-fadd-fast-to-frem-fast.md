# Fast-math intrinsics: `fadd_fast`, `fsub_fast`, `fmul_fast`, `fdiv_fast` and `frem_fast`

## `fadd_fast`

```rust
pub unsafe fn fadd_fast<T: FloatPrimitive>(a: T, b: T) -> T
```

`std::intrinsics::fadd_fast`, also `core::intrinsics::fadd_fast`. Nightly-only: `core_intrinsics`.

Float addition that allows optimizations based on algebraic rules.
Requires that inputs and output of the operation are finite, causing UB otherwise.

This intrinsic does not have a stable counterpart.

## `fsub_fast`

```rust
pub unsafe fn fsub_fast<T: FloatPrimitive>(a: T, b: T) -> T
```

`std::intrinsics::fsub_fast`, also `core::intrinsics::fsub_fast`. Nightly-only: `core_intrinsics`.

Float subtraction that allows optimizations based on algebraic rules.
Requires that inputs and output of the operation are finite, causing UB otherwise.

This intrinsic does not have a stable counterpart.

## `fmul_fast`

```rust
pub unsafe fn fmul_fast<T: FloatPrimitive>(a: T, b: T) -> T
```

`std::intrinsics::fmul_fast`, also `core::intrinsics::fmul_fast`. Nightly-only: `core_intrinsics`.

Float multiplication that allows optimizations based on algebraic rules.
Requires that inputs and output of the operation are finite, causing UB otherwise.

This intrinsic does not have a stable counterpart.

## `fdiv_fast`

```rust
pub unsafe fn fdiv_fast<T: FloatPrimitive>(a: T, b: T) -> T
```

`std::intrinsics::fdiv_fast`, also `core::intrinsics::fdiv_fast`. Nightly-only: `core_intrinsics`.

Float division that allows optimizations based on algebraic rules.
Requires that inputs and output of the operation are finite, causing UB otherwise.

This intrinsic does not have a stable counterpart.

## `frem_fast`

```rust
pub unsafe fn frem_fast<T: FloatPrimitive>(a: T, b: T) -> T
```

`std::intrinsics::frem_fast`, also `core::intrinsics::frem_fast`. Nightly-only: `core_intrinsics`.

Float remainder that allows optimizations based on algebraic rules.
Requires that inputs and output of the operation are finite, causing UB otherwise.

This intrinsic does not have a stable counterpart.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L1655).
