# Signed integer types: absolute value that clamps or wraps with `saturating_abs` and `wrapping_abs`

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

## `saturating_abs`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn saturating_abs(self) -> Self
```

`impl i64`. Stable since 1.45.0; const since 1.47.0.

Saturating absolute value. Computes `self.abs()`, returning `MAX` if `self == MIN` instead of overflowing.

### Examples

```rust
assert_eq!(100i64.saturating_abs(), 100);
assert_eq!((-100i64).saturating_abs(), 100);
assert_eq!(i64::MIN.saturating_abs(), i64::MAX);
assert_eq!((i64::MIN + 1).saturating_abs(), i64::MAX);
```

## `wrapping_abs`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn wrapping_abs(self) -> Self
```

`impl i64`. Stable since 1.13.0; const since 1.32.0.

Wrapping (modular) absolute value. Computes `self.abs()`, wrapping around at
the boundary of the type.

The only case where such wrapping can occur is when one takes the absolute value of the negative
minimal value for the type; this is a positive value that is too large to represent in the type. In
such a case, this function returns [`MIN`](../min.md#min) itself.

### Examples

```rust
assert_eq!(100i64.wrapping_abs(), 100);
assert_eq!((-100i64).wrapping_abs(), 100);
assert_eq!(i64::MIN.wrapping_abs(), i64::MIN);
assert_eq!((-128i8).wrapping_abs() as u8, 128);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
