# `NonZero` signed integers: absolute value that clamps or wraps with `saturating_abs` and `wrapping_abs`

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

## `saturating_abs`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn saturating_abs(self) -> Self
```

`impl NonZero<i64>`. Stable since 1.64.0; const since 1.64.0.

Saturating absolute value, see
[`i64::saturating_abs`](../../../primitive-types/integer-types/sign-and-absolute-value/saturating-abs-and-wrapping-abs.md#saturating_abs).

### Example

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let pos = NonZero::new(1i64)?;
let neg = NonZero::new(-1i64)?;
let min = NonZero::new(i64::MIN)?;
let min_plus = NonZero::new(i64::MIN + 1)?;
let max = NonZero::new(i64::MAX)?;

assert_eq!(pos, pos.saturating_abs());
assert_eq!(pos, neg.saturating_abs());
assert_eq!(max, min.saturating_abs());
assert_eq!(max, min_plus.saturating_abs());
# Some(())
# }
```

## `wrapping_abs`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn wrapping_abs(self) -> Self
```

`impl NonZero<i64>`. Stable since 1.64.0; const since 1.64.0.

Wrapping absolute value, see
[`i64::wrapping_abs`](../../../primitive-types/integer-types/sign-and-absolute-value/saturating-abs-and-wrapping-abs.md#wrapping_abs).

### Example

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let pos = NonZero::new(1i64)?;
let neg = NonZero::new(-1i64)?;
let min = NonZero::new(i64::MIN)?;
# let max = NonZero::new(i64::MAX)?;

assert_eq!(pos, pos.wrapping_abs());
assert_eq!(pos, neg.wrapping_abs());
assert_eq!(min, min.wrapping_abs());
assert_eq!(max, (-max).wrapping_abs());
# Some(())
# }
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
