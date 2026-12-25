# Integer types: multiplication that reports overflow with `checked_mul` and `overflowing_mul`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `checked_mul`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_mul(self, rhs: Self) -> Option<Self>
```

`impl i64`. Stable since 1.0.0; const since 1.47.0.

For the signed types:

Checked integer multiplication. Computes `self * rhs`, returning `None` if
overflow occurred.

For the unsigned types:

Checked integer multiplication. Computes `self * rhs`, returning
`None` if overflow occurred.

### Examples

For the signed types:

```rust
assert_eq!(i64::MAX.checked_mul(1), Some(i64::MAX));
assert_eq!(i64::MAX.checked_mul(2), None);
```

For the unsigned types:

```rust
assert_eq!(5u64.checked_mul(1), Some(5));
assert_eq!(u64::MAX.checked_mul(2), None);
```

## `overflowing_mul`

For the signed types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn overflowing_mul(self, rhs: Self) -> (Self, bool)
```

`impl i64`. Stable since 1.7.0; const since 1.32.0.

Calculates the multiplication of `self` and `rhs`.

Returns a tuple of the multiplication along with a boolean indicating whether an arithmetic overflow
would occur. If an overflow would have occurred then the wrapped value is returned.

For the unsigned types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn overflowing_mul(self, rhs: Self) -> (Self, bool)
```

`impl u64`. Stable since 1.7.0; const since 1.32.0.

Calculates the multiplication of `self` and `rhs`.

Returns a tuple of the multiplication along with a boolean
indicating whether an arithmetic overflow would occur. If an
overflow would have occurred then the wrapped value is returned.

If you want the *value* of the overflow, rather than just *whether*
an overflow occurred, see [`Self::carrying_mul`](carrying-mul-u64.md#carrying_mul).

### Examples

For the signed types:

```rust
assert_eq!(5i64.overflowing_mul(2), (10, false));
assert_eq!(1_000_000_000i32.overflowing_mul(10), (1410065408, true));
```

For the unsigned types:

Please note that this example is shared among integer types, which is why `u32` is used.

```rust
assert_eq!(5u32.overflowing_mul(2), (10, false));
assert_eq!(1_000_000_000u32.overflowing_mul(10), (1410065408, true));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
