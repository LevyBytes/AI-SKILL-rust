# Integer types: exponentiation that reports overflow with `checked_pow` and `overflowing_pow`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `checked_pow`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_pow(self, exp: u32) -> Option<Self>
```

`impl i64`. Stable since 1.34.0; const since 1.50.0.

Checked exponentiation. Computes `self.pow(exp)`, returning `None` if
overflow occurred.

### Examples

For the signed types:

```rust
assert_eq!(8i64.checked_pow(2), Some(64));
assert_eq!(0_i64.checked_pow(0), Some(1));
assert_eq!(i64::MAX.checked_pow(2), None);
```

For the unsigned types:

```rust
assert_eq!(2u64.checked_pow(5), Some(32));
assert_eq!(0_u64.checked_pow(0), Some(1));
assert_eq!(u64::MAX.checked_pow(2), None);
```

## `overflowing_pow`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn overflowing_pow(self, exp: u32) -> (Self, bool)
```

`impl i64`. Stable since 1.34.0; const since 1.50.0.

Raises self to the power of `exp`, using exponentiation by squaring.

Returns a tuple of the exponentiation along with a bool indicating
whether an overflow happened.

### Examples

For the signed types:

```rust
assert_eq!(3i64.overflowing_pow(4), (81, false));
assert_eq!(0_i64.overflowing_pow(0), (1, false));
assert_eq!(3i8.overflowing_pow(5), (-13, true));
```

For the unsigned types:

```rust
assert_eq!(3u64.overflowing_pow(5), (243, false));
assert_eq!(0_u64.overflowing_pow(0), (1, false));
assert_eq!(3u8.overflowing_pow(6), (217, true));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
