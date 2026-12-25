# `NonZero` signed integers: negation that reports overflow with `checked_neg` and `overflowing_neg`

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

## `checked_neg`

```rust
pub const fn checked_neg(self) -> Option<Self>
```

`impl NonZero<i64>`. Stable since 1.71.0; const since 1.71.0.

Checked negation. Computes `-self`,
returning `None` if `self == NonZero::<i64>::MIN`.

### Example

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let pos_five = NonZero::new(5i64)?;
let neg_five = NonZero::new(-5i64)?;
let min = NonZero::new(i64::MIN)?;

assert_eq!(pos_five.checked_neg(), Some(neg_five));
assert_eq!(min.checked_neg(), None);
# Some(())
# }
```

## `overflowing_neg`

```rust
pub const fn overflowing_neg(self) -> (Self, bool)
```

`impl NonZero<i64>`. Stable since 1.71.0; const since 1.71.0.

Negates self, overflowing if this is equal to the minimum value.

See [`i64::overflowing_neg`](../../../primitive-types/integer-types/arithmetic/checked-neg-and-overflowing-neg.md#overflowing_neg)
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

assert_eq!(pos_five.overflowing_neg(), (neg_five, false));
assert_eq!(min.overflowing_neg(), (min, true));
# Some(())
# }
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
