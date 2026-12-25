# Integer types: addition that reports overflow with `checked_add` and `overflowing_add`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `checked_add`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_add(self, rhs: Self) -> Option<Self>
```

`impl i64`. Stable since 1.0.0; const since 1.47.0.

Checked integer addition. Computes `self + rhs`, returning `None`
if overflow occurred.

### Examples

```rust
assert_eq!((i64::MAX - 2).checked_add(1), Some(i64::MAX - 1));
assert_eq!((i64::MAX - 2).checked_add(3), None);
```

## `overflowing_add`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn overflowing_add(self, rhs: Self) -> (Self, bool)
```

`impl i64`. Stable since 1.7.0; const since 1.32.0.

Calculates `self` + `rhs`.

For the signed types:

Returns a tuple of the addition along with a boolean indicating
whether an arithmetic overflow would occur. If an overflow would have
occurred then the wrapped value is returned (negative if overflowed
above [`MAX`](../max.md#max), non-negative if below [`MIN`](../min.md#min)).

For the unsigned types:

Returns a tuple of the addition along with a boolean indicating
whether an arithmetic overflow would occur. If an overflow would
have occurred then the wrapped value is returned.

### Examples

For the signed types:

```rust
assert_eq!(5i64.overflowing_add(2), (7, false));
assert_eq!(i64::MAX.overflowing_add(1), (i64::MIN, true));
```

For the unsigned types:

```rust
assert_eq!(5u64.overflowing_add(2), (7, false));
assert_eq!(u64::MAX.overflowing_add(1), (0, true));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
