# `NonZero` signed integers: testing the sign with `is_positive` and `is_negative`

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

## `is_positive`

```rust
#[must_use]
pub const fn is_positive(self) -> bool
```

`impl NonZero<i64>`. Stable since 1.71.0; const since 1.71.0.

Returns `true` if `self` is positive and `false` if the
number is negative.

### Example

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let pos_five = NonZero::new(5i64)?;
let neg_five = NonZero::new(-5i64)?;

assert!(pos_five.is_positive());
assert!(!neg_five.is_positive());
# Some(())
# }
```

## `is_negative`

```rust
#[must_use]
pub const fn is_negative(self) -> bool
```

`impl NonZero<i64>`. Stable since 1.71.0; const since 1.71.0.

Returns `true` if `self` is negative and `false` if the
number is positive.

### Example

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let pos_five = NonZero::new(5i64)?;
let neg_five = NonZero::new(-5i64)?;

assert!(neg_five.is_negative());
assert!(!pos_five.is_negative());
# Some(())
# }
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
