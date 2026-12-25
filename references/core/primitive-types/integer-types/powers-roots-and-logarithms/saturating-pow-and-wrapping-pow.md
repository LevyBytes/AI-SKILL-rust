# Integer types: exponentiation that clamps or wraps with `saturating_pow` and `wrapping_pow`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `saturating_pow`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn saturating_pow(self, exp: u32) -> Self
```

`impl i64`. Stable since 1.34.0; const since 1.50.0.

Saturating integer exponentiation. Computes `self.pow(exp)`,
saturating at the numeric bounds instead of overflowing.

### Examples

For the signed types:

```rust
assert_eq!((-4i64).saturating_pow(3), -64);
assert_eq!(0_i64.saturating_pow(0), 1);
assert_eq!(i64::MIN.saturating_pow(2), i64::MAX);
assert_eq!(i64::MIN.saturating_pow(3), i64::MIN);
```

For the unsigned types:

```rust
assert_eq!(4u64.saturating_pow(3), 64);
assert_eq!(0_u64.saturating_pow(0), 1);
assert_eq!(u64::MAX.saturating_pow(2), u64::MAX);
```

## `wrapping_pow`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn wrapping_pow(self, exp: u32) -> Self
```

`impl i64`. Stable since 1.34.0; const since 1.50.0.

Wrapping (modular) exponentiation. Computes `self.pow(exp)`,
wrapping around at the boundary of the type.

### Examples

For the signed types:

```rust
assert_eq!(3i64.wrapping_pow(4), 81);
assert_eq!(3i8.wrapping_pow(5), -13);
assert_eq!(3i8.wrapping_pow(6), -39);
assert_eq!(0_i64.wrapping_pow(0), 1);
```

For the unsigned types:

```rust
assert_eq!(3u64.wrapping_pow(5), 243);
assert_eq!(3u8.wrapping_pow(6), 217);
assert_eq!(0_u64.wrapping_pow(0), 1);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
