# Integer types: Euclidean division that returns `None` with `checked_div_euclid` and `checked_rem_euclid`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `checked_div_euclid`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_div_euclid(self, rhs: Self) -> Option<Self>
```

`impl i64`. Stable since 1.38.0; const since 1.52.0.

For the signed types:

Checked Euclidean division. Computes `self.div_euclid(rhs)`,
returning `None` if `rhs == 0` or the division results in overflow.

For the unsigned types:

Checked Euclidean division. Computes `self.div_euclid(rhs)`, returning `None`
if `rhs == 0`.

### Examples

For `i64` and `isize`:

```rust
assert_eq!((i64::MIN + 1).checked_div_euclid(-1), Some(9223372036854775807));
assert_eq!(i64::MIN.checked_div_euclid(-1), None);
assert_eq!((1i64).checked_div_euclid(0), None);
```

## `checked_rem_euclid`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_rem_euclid(self, rhs: Self) -> Option<Self>
```

`impl i64`. Stable since 1.38.0; const since 1.52.0.

For the signed types:

Checked Euclidean remainder. Computes `self.rem_euclid(rhs)`, returning `None`
if `rhs == 0` or the division results in overflow.

For the unsigned types:

Checked Euclidean modulo. Computes `self.rem_euclid(rhs)`, returning `None`
if `rhs == 0`.

### Examples

For the signed types:

```rust
assert_eq!(5i64.checked_rem_euclid(2), Some(1));
assert_eq!(5i64.checked_rem_euclid(0), None);
assert_eq!(i64::MIN.checked_rem_euclid(-1), None);
```

For the unsigned types:

```rust
assert_eq!(5u64.checked_rem_euclid(2), Some(1));
assert_eq!(5u64.checked_rem_euclid(0), None);
```

Examples for [`i8`, `i16`, `i32`, `i128`, `u8`, `u16`, `u32`, `u64`, `u128` and `usize`](checked-div-euclid-and-checked-rem-euclid-examples.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
