# Signed integer types: subtracting an unsigned integer with `saturating_sub_unsigned` and `wrapping_sub_unsigned`

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `saturating_sub_unsigned`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn saturating_sub_unsigned(self, rhs: u64) -> Self
```

`impl i64`. Stable since 1.66.0; const since 1.66.0.

Saturating subtraction with an unsigned integer. Computes `self - rhs`,
saturating at the numeric bounds instead of overflowing.

### Examples

```rust
assert_eq!(100i64.saturating_sub_unsigned(127), -27);
assert_eq!(i64::MIN.saturating_sub_unsigned(100), i64::MIN);
```

## `wrapping_sub_unsigned`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn wrapping_sub_unsigned(self, rhs: u64) -> Self
```

`impl i64`. Stable since 1.66.0; const since 1.66.0.

Wrapping (modular) subtraction with an unsigned integer. Computes
`self - rhs`, wrapping around at the boundary of the type.

### Examples

```rust
assert_eq!(0i64.wrapping_sub_unsigned(127), -127);
assert_eq!((-2i64).wrapping_sub_unsigned(u64::MAX), -1);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
