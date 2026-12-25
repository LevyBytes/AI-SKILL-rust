# `NonZero` signed integers: negation that clamps or wraps with `saturating_neg` and `wrapping_neg`

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

## `saturating_neg`

```rust
pub const fn saturating_neg(self) -> Self
```

`impl NonZero<i64>`. Stable since 1.71.0; const since 1.71.0.

Saturating negation. Computes `-self`,
returning [`NonZero::<i64>::MAX`](max.md#max)
if `self == NonZero::<i64>::MIN`
instead of overflowing.

### Example

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let pos_five = NonZero::new(5i64)?;
let neg_five = NonZero::new(-5i64)?;
let min = NonZero::new(i64::MIN)?;
let min_plus_one = NonZero::new(i64::MIN + 1)?;
let max = NonZero::new(i64::MAX)?;

assert_eq!(pos_five.saturating_neg(), neg_five);
assert_eq!(min.saturating_neg(), max);
assert_eq!(max.saturating_neg(), min_plus_one);
# Some(())
# }
```

## `wrapping_neg`

```rust
pub const fn wrapping_neg(self) -> Self
```

`impl NonZero<i64>`. Stable since 1.71.0; const since 1.71.0.

Wrapping (modular) negation. Computes `-self`, wrapping around at the boundary
of the type.

See [`i64::wrapping_neg`](../../../primitive-types/integer-types/arithmetic/saturating-neg-and-wrapping-neg.md#wrapping_neg)
for documentation on overflow behavior.

### Example

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let pos_five = NonZero::new(5i64)?;
let neg_five = NonZero::new(-5i64)?;
let min = NonZero::new(i64::MIN)?;

assert_eq!(pos_five.wrapping_neg(), neg_five);
assert_eq!(min.wrapping_neg(), min);
# Some(())
# }
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
