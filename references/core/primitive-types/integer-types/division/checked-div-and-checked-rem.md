# Integer types: division that returns `None` with `checked_div` and `checked_rem`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `checked_div`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_div(self, rhs: Self) -> Option<Self>
```

`impl i64`. Stable since 1.0.0; const since 1.52.0.

For the signed types:

Checked integer division. Computes `self / rhs`, returning `None` if `rhs == 0`
or the division results in overflow.

For the unsigned types:

Checked integer division. Computes `self / rhs`, returning `None`
if `rhs == 0`.

### Examples

For `i64` and `isize`:

```rust
assert_eq!((i64::MIN + 1).checked_div(-1), Some(9223372036854775807));
assert_eq!(i64::MIN.checked_div(-1), None);
assert_eq!((1i64).checked_div(0), None);
```

## `checked_rem`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_rem(self, rhs: Self) -> Option<Self>
```

`impl i64`. Stable since 1.7.0; const since 1.52.0.

For the signed types:

Checked integer remainder. Computes `self % rhs`, returning `None` if
`rhs == 0` or the division results in overflow.

For the unsigned types:

Checked integer remainder. Computes `self % rhs`, returning `None`
if `rhs == 0`.

### Examples

For the signed types:

```rust
assert_eq!(5i64.checked_rem(2), Some(1));
assert_eq!(5i64.checked_rem(0), None);
assert_eq!(i64::MIN.checked_rem(-1), None);
```

For the unsigned types:

```rust
assert_eq!(5u64.checked_rem(2), Some(1));
assert_eq!(5u64.checked_rem(0), None);
```

Examples for [`i8`, `i16`, `i32`, `i128`, `u8`, `u16`, `u32`, `u64`, `u128` and `usize`](checked-div-and-checked-rem-examples.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
