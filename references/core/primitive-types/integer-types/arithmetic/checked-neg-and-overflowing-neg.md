# Integer types: negation that reports overflow with `checked_neg` and `overflowing_neg`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `checked_neg`

For the signed types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_neg(self) -> Option<Self>
```

`impl i64`. Stable since 1.7.0; const since 1.47.0.

Checked negation. Computes `-self`, returning `None` if `self == MIN`.

For the unsigned types:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_neg(self) -> Option<Self>
```

`impl u64`. Stable since 1.7.0; const since 1.47.0.

Checked negation. Computes `-self`, returning `None` unless `self == 0`.

Note that negating any positive integer will overflow.

### Examples

For the signed types:

```rust
assert_eq!(5i64.checked_neg(), Some(-5));
assert_eq!(i64::MIN.checked_neg(), None);
```

For the unsigned types:

```rust
assert_eq!(0u64.checked_neg(), Some(0));
assert_eq!(1u64.checked_neg(), None);
```

## `overflowing_neg`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn overflowing_neg(self) -> (Self, bool)
```

`impl i64`. Stable since 1.7.0; const since 1.32.0.

For the signed types:

Negates self, overflowing if this is equal to the minimum value.

For the unsigned types:

Negates self in an overflowing fashion.

For the signed types:

Returns a tuple of the negated version of self along with a boolean indicating whether an overflow
happened. If `self` is the minimum value (e.g., [`i32::MIN`](../min.md#min) for values of type [`i32`](../signed-types.md)), then the
minimum value will be returned again and `true` will be returned for an overflow happening.

For the unsigned types:

Returns `!self + 1` using wrapping operations to return the value
that represents the negation of this unsigned value. Note that for
positive unsigned values overflow always occurs, but negating 0 does
not overflow.

### Examples

For the signed types:

```rust
assert_eq!(2i64.overflowing_neg(), (-2, false));
assert_eq!(i64::MIN.overflowing_neg(), (i64::MIN, true));
```

For the unsigned types:

```rust
assert_eq!(0u64.overflowing_neg(), (0, false));
assert_eq!(2u64.overflowing_neg(), (-2i32 as u64, true));
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
