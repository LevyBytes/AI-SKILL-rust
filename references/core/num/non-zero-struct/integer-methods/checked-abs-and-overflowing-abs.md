# `NonZero` signed integers: absolute value that reports overflow with `checked_abs` and `overflowing_abs`

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

## `checked_abs`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_abs(self) -> Option<Self>
```

`impl NonZero<i64>`. Stable since 1.64.0; const since 1.64.0.

Checked absolute value.
Checks for overflow and returns [`None`](../../../option/option-enum/option-enum.md) if
`self == NonZero::<i64>::MIN`.
The result cannot be zero.

### Example

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let pos = NonZero::new(1i64)?;
let neg = NonZero::new(-1i64)?;
let min = NonZero::new(i64::MIN)?;

assert_eq!(Some(pos), neg.checked_abs());
assert_eq!(None, min.checked_abs());
# Some(())
# }
```

## `overflowing_abs`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn overflowing_abs(self) -> (Self, bool)
```

`impl NonZero<i64>`. Stable since 1.64.0; const since 1.64.0.

Computes the absolute value of self,
with overflow information, see
[`i64::overflowing_abs`](../../../primitive-types/integer-types/sign-and-absolute-value/checked-abs-and-overflowing-abs.md#overflowing_abs).

### Example

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let pos = NonZero::new(1i64)?;
let neg = NonZero::new(-1i64)?;
let min = NonZero::new(i64::MIN)?;

assert_eq!((pos, false), pos.overflowing_abs());
assert_eq!((pos, false), neg.overflowing_abs());
assert_eq!((min, true), min.overflowing_abs());
# Some(())
# }
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
