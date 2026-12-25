# Signed integer types: absolute value that reports overflow with `checked_abs` and `overflowing_abs`

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

## `checked_abs`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_abs(self) -> Option<Self>
```

`impl i64`. Stable since 1.13.0; const since 1.47.0.

Checked absolute value. Computes `self.abs()`, returning `None` if
`self == MIN`.

### Examples

```rust
assert_eq!((-5i64).checked_abs(), Some(5));
assert_eq!(i64::MIN.checked_abs(), None);
```

## `overflowing_abs`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn overflowing_abs(self) -> (Self, bool)
```

`impl i64`. Stable since 1.13.0; const since 1.32.0.

Computes the absolute value of `self`.

For `i8`, `i16`, `i32`, `i64` and `isize`:

Returns a tuple of the absolute version of self along with a boolean indicating whether an overflow
happened. If self is the minimum value
(e.g., [`i64::MIN`](../min.md#min) for values of type [`i64`](../signed-types.md)),
then the minimum value will be returned again and true will be returned
for an overflow happening.

For `i128`:

Returns a tuple of the absolute version of self along with a boolean indicating whether an overflow
happened. If self is the minimum value
(e.g., [`i128::MIN`](../min.md#min) for values of type [`i128`](../c-abi-compatibility.md)),
then the minimum value will be returned again and true will be returned
for an overflow happening.

### Examples

```rust
assert_eq!(10i64.overflowing_abs(), (10, false));
assert_eq!((-10i64).overflowing_abs(), (10, false));
assert_eq!((i64::MIN).overflowing_abs(), (i64::MIN, true));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
