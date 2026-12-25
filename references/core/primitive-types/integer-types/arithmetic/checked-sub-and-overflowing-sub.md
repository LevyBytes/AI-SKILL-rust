# Integer types: subtraction that reports overflow with `checked_sub` and `overflowing_sub`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `checked_sub`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_sub(self, rhs: Self) -> Option<Self>
```

`impl i64`. Stable since 1.0.0; const since 1.47.0.

For the signed types:

Checked integer subtraction. Computes `self - rhs`, returning `None` if
overflow occurred.

For the unsigned types:

Checked integer subtraction. Computes `self - rhs`, returning
`None` if overflow occurred.

### Examples

For the signed types:

```rust
assert_eq!((i64::MIN + 2).checked_sub(1), Some(i64::MIN + 1));
assert_eq!((i64::MIN + 2).checked_sub(3), None);
```

For the unsigned types:

```rust
assert_eq!(1u64.checked_sub(1), Some(0));
assert_eq!(0u64.checked_sub(1), None);
```

## `overflowing_sub`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn overflowing_sub(self, rhs: Self) -> (Self, bool)
```

`impl i64`. Stable since 1.7.0; const since 1.32.0.

Calculates `self` - `rhs`.

For the signed types:

Returns a tuple of the subtraction along with a boolean indicating whether an arithmetic overflow
would occur. If an overflow would have occurred then the wrapped value is returned
(negative if overflowed above [`MAX`](../max.md#max), non-negative if below [`MIN`](../min.md#min)).

For the unsigned types:

Returns a tuple of the subtraction along with a boolean indicating
whether an arithmetic overflow would occur. If an overflow would
have occurred then the wrapped value is returned.

### Examples

For the signed types:

```rust
assert_eq!(5i64.overflowing_sub(2), (3, false));
assert_eq!(i64::MIN.overflowing_sub(1), (i64::MAX, true));
```

For the unsigned types:

```rust
assert_eq!(5u64.overflowing_sub(2), (3, false));
assert_eq!(0u64.overflowing_sub(1), (u64::MAX, true));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
