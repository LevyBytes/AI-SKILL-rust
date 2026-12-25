# Integer types: subtraction that clamps or wraps with `saturating_sub` and `wrapping_sub`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `saturating_sub`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn saturating_sub(self, rhs: Self) -> Self
```

`impl i64`. Stable since 1.0.0; const since 1.47.0.

For the signed types:

Saturating integer subtraction. Computes `self - rhs`, saturating at the
numeric bounds instead of overflowing.

For the unsigned types:

Saturating integer subtraction. Computes `self - rhs`, saturating
at the numeric bounds instead of overflowing.

### Examples

For the signed types:

```rust
assert_eq!(100i64.saturating_sub(127), -27);
assert_eq!(i64::MIN.saturating_sub(100), i64::MIN);
assert_eq!(i64::MAX.saturating_sub(-1), i64::MAX);
```

For the unsigned types:

```rust
assert_eq!(100u64.saturating_sub(27), 73);
assert_eq!(13u64.saturating_sub(127), 0);
```

## `wrapping_sub`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn wrapping_sub(self, rhs: Self) -> Self
```

`impl i64`. Stable since 1.0.0; const since 1.32.0.

For the signed types:

Wrapping (modular) subtraction. Computes `self - rhs`, wrapping around at the
boundary of the type.

For the unsigned types:

Wrapping (modular) subtraction. Computes `self - rhs`,
wrapping around at the boundary of the type.

### Examples

For the signed types:

```rust
assert_eq!(0i64.wrapping_sub(127), -127);
assert_eq!((-2i64).wrapping_sub(i64::MAX), i64::MAX);
```

For the unsigned types:

```rust
assert_eq!(100u64.wrapping_sub(100), 0);
assert_eq!(100u64.wrapping_sub(u64::MAX), 101);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
