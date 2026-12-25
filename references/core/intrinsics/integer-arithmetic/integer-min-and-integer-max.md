# Integer intrinsics: `integer_min` and `integer_max`

## `integer_min`

```rust
pub const fn integer_min<T: IntegerPrimitive>(a: T, b: T) -> T
```

`std::intrinsics::integer_min`, also `core::intrinsics::integer_min`. Nightly-only: `core_intrinsics`; const is nightly-only: `const_cmp`.

Integer `min`imum, signed or unsigned depending on `T`.

Allowed only on `uN`, `iN`, `usize`, and `isize`.
(Not on `bool` nor on `char`.)

Stabilized as [`u16::min`](../../primitive-types/integer-types/min.md#min) and [`i64::min`](../../primitive-types/integer-types/min.md#min) and similar.

## `integer_max`

```rust
pub const fn integer_max<T: IntegerPrimitive>(a: T, b: T) -> T
```

`std::intrinsics::integer_max`, also `core::intrinsics::integer_max`. Nightly-only: `core_intrinsics`; const is nightly-only: `const_cmp`.

Integer `max`imum, signed or unsigned depending on `T`.

Allowed only on `uN`, `iN`, `usize`, and `isize`.
(Not on `bool` nor on `char`.)

Stabilized as [`u16::max`](../../primitive-types/integer-types/max.md#max) and [`i64::max`](../../primitive-types/integer-types/max.md#max) and similar.

Source: [`intrinsics`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/mod.rs#L1748).
