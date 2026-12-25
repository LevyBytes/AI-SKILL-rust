# `NonZero` integers: exponentiation with `checked_pow` and `saturating_pow`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `checked_pow`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_pow(self, other: u32) -> Option<Self>
```

`impl NonZero<i64>`. Stable since 1.64.0; const since 1.64.0.

Raises non-zero value to an integer power.
Checks for overflow and returns [`None`](../../../option/option-enum/option-enum.md) on overflow.
As a consequence, the result cannot wrap to zero.

### Examples

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let three = NonZero::new(3i64)?;
let twenty_seven = NonZero::new(27i64)?;
let half_max = NonZero::new(i64::MAX / 2)?;

assert_eq!(Some(twenty_seven), three.checked_pow(3));
assert_eq!(None, half_max.checked_pow(3));
# Some(())
# }
```

## `saturating_pow`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn saturating_pow(self, other: u32) -> Self
```

`impl NonZero<i64>`. Stable since 1.64.0; const since 1.64.0.

For the signed types:

Raise non-zero value to an integer power.
Return [`NonZero::<i64>::MIN`](bits-and-min.md#min) or [`NonZero::<i64>::MAX`](max.md#max) on overflow.

For `u8`:

Raise non-zero value to an integer power.
Return [`NonZero::<u8>::MAX`](max.md#max) on overflow.

For `u16`, `u32`, `u64`, `u128` and `usize`:

Raise non-zero value to an integer power.
Return [`NonZero::<u64>::MAX`](max.md#max) on overflow.

### Examples

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let three = NonZero::new(3i64)?;
let twenty_seven = NonZero::new(27i64)?;
let max = NonZero::new(i64::MAX)?;

assert_eq!(twenty_seven, three.saturating_pow(3));
assert_eq!(max, max.saturating_pow(3));
# Some(())
# }
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
