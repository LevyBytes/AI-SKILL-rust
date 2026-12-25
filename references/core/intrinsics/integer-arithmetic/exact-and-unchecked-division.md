# Division intrinsics: `exact_div`, `unchecked_div` and `unchecked_rem`

## `exact_div`

```rust
pub const unsafe fn exact_div<T: Copy>(x: T, y: T) -> T
```

`std::intrinsics::exact_div`, also `core::intrinsics::exact_div`. Nightly-only: `core_intrinsics`.

Performs an exact division, resulting in undefined behavior where
`x % y != 0` or `y == 0` or `x == T::MIN && y == -1`

This intrinsic does not have a stable counterpart.

## `unchecked_div`

```rust
pub const unsafe fn unchecked_div<T: Copy>(x: T, y: T) -> T
```

`std::intrinsics::unchecked_div`, also `core::intrinsics::unchecked_div`. Nightly-only: `core_intrinsics`.

Performs an unchecked division, resulting in undefined behavior
where `y == 0` or `x == T::MIN && y == -1`

Safe wrappers for this intrinsic are available on the integer
primitives via the `checked_div` method. For example,
[`u32::checked_div`](../../primitive-types/integer-types/division/checked-div-and-checked-rem.md#checked_div)

## `unchecked_rem`

```rust
pub const unsafe fn unchecked_rem<T: Copy>(x: T, y: T) -> T
```

`std::intrinsics::unchecked_rem`, also `core::intrinsics::unchecked_rem`. Nightly-only: `core_intrinsics`.

Returns the remainder of an unchecked division, resulting in
undefined behavior when `y == 0` or `x == T::MIN && y == -1`

Safe wrappers for this intrinsic are available on the integer
primitives via the `checked_rem` method. For example,
[`u32::checked_rem`](../../primitive-types/integer-types/division/checked-div-and-checked-rem.md#checked_rem)

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L2049).
