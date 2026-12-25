# `NonZero` integers: `checked_mul` and `saturating_mul`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `checked_mul`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_mul(self, other: Self) -> Option<Self>
```

`impl NonZero<i64>`. Stable since 1.64.0; const since 1.64.0.

Multiplies two non-zero integers together.
Checks for overflow and returns [`None`](../../../option/option-enum/option-enum.md) on overflow.
As a consequence, the result cannot wrap to zero.

### Examples

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let two = NonZero::new(2i64)?;
let four = NonZero::new(4i64)?;
let max = NonZero::new(i64::MAX)?;

assert_eq!(Some(four), two.checked_mul(two));
assert_eq!(None, max.checked_mul(two));
# Some(())
# }
```

## `saturating_mul`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn saturating_mul(self, other: Self) -> Self
```

`impl NonZero<i64>`. Stable since 1.64.0; const since 1.64.0.

For `i8`, `i16`, `i32`, `i64`, `i128`, `isize`, `u16`, `u32`, `u64`, `u128` and `usize`:

Multiplies two non-zero integers together.
Return [`NonZero::<i64>::MAX`](max.md#max) on overflow.

For `u8`:

Multiplies two non-zero integers together.
Return [`NonZero::<u8>::MAX`](max.md#max) on overflow.

### Examples

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let two = NonZero::new(2i64)?;
let four = NonZero::new(4i64)?;
let max = NonZero::new(i64::MAX)?;

assert_eq!(four, two.saturating_mul(two));
assert_eq!(max, four.saturating_mul(max));
# Some(())
# }
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
