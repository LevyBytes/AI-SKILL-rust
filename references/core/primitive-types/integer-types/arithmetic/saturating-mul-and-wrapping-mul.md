# Integer types: multiplication that clamps or wraps with `saturating_mul` and `wrapping_mul`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `saturating_mul`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn saturating_mul(self, rhs: Self) -> Self
```

`impl i64`. Stable since 1.7.0; const since 1.47.0.

For the signed types:

Saturating integer multiplication. Computes `self * rhs`, saturating at the
numeric bounds instead of overflowing.

For the unsigned types:

Saturating integer multiplication. Computes `self * rhs`,
saturating at the numeric bounds instead of overflowing.

### Examples

For the signed types:

```rust
assert_eq!(10i64.saturating_mul(12), 120);
assert_eq!(i64::MAX.saturating_mul(10), i64::MAX);
assert_eq!(i64::MIN.saturating_mul(10), i64::MIN);
```

For the unsigned types:

```rust
assert_eq!(2u64.saturating_mul(10), 20);
assert_eq!((u64::MAX).saturating_mul(10), u64::MAX);
```

## `wrapping_mul`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn wrapping_mul(self, rhs: Self) -> Self
```

`impl i64`. Stable since 1.0.0; const since 1.32.0.

For the signed types:

Wrapping (modular) multiplication. Computes `self * rhs`, wrapping around at
the boundary of the type.

For the unsigned types:

Wrapping (modular) multiplication. Computes `self * rhs`, wrapping around at the boundary of the type.

### Examples

For the signed types:

```rust
assert_eq!(10i64.wrapping_mul(12), 120);
assert_eq!(11i8.wrapping_mul(12), -124);
```

For the unsigned types:

Please note that this example is shared among integer types, which is why `u8` is used.

```rust
assert_eq!(10u8.wrapping_mul(12), 120);
assert_eq!(25u8.wrapping_mul(12), 44);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
