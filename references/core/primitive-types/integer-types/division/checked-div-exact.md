# Integer types: `checked_div_exact`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `checked_div_exact`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_div_exact(self, rhs: Self) -> Option<Self>
```

`impl i64`. Nightly-only: `exact_div`.

For the signed types:

Checked integer division without remainder. Computes `self / rhs`,
returning `None` if `rhs == 0`, the division results in overflow,
or `self % rhs != 0`.

For the unsigned types:

Checked integer division without remainder. Computes `self / rhs`,
returning `None` if `rhs == 0` or if `self % rhs != 0`.

### Examples

For `i64` and `isize`:

```rust
#![feature(exact_div)]
assert_eq!((i64::MIN + 1).checked_div_exact(-1), Some(9223372036854775807));
assert_eq!((-5i64).checked_div_exact(2), None);
assert_eq!(i64::MIN.checked_div_exact(-1), None);
assert_eq!((1i64).checked_div_exact(0), None);
```

Examples for [`i8`, `i16`, `i32`, `i128`, `u8`, `u16`, `u32`, `u64`, `u128` and `usize`](checked-div-exact-examples.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
