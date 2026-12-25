# `NonZero` signed integers: absolute value with `abs` and `unsigned_abs`

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

## `abs`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn abs(self) -> Self
```

`impl NonZero<i64>`. Stable since 1.64.0; const since 1.64.0.

Computes the absolute value of self.
See [`i64::abs`](../../../primitive-types/integer-types/sign-and-absolute-value/abs-strict-abs-and-unsigned-abs.md#abs)
for documentation on overflow behavior.

### Example

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let pos = NonZero::new(1i64)?;
let neg = NonZero::new(-1i64)?;

assert_eq!(pos, pos.abs());
assert_eq!(pos, neg.abs());
# Some(())
# }
```

## `unsigned_abs`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn unsigned_abs(self) -> NonZero<u64>
```

`impl NonZero<i64>`. Stable since 1.64.0; const since 1.64.0.

Computes the absolute value of self
without any wrapping or panicking.

### Example

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let u_pos = NonZero::new(1u64)?;
let i_pos = NonZero::new(1i64)?;
let i_neg = NonZero::new(-1i64)?;
let i_min = NonZero::new(i64::MIN)?;
let u_max = NonZero::new(u64::MAX / 2 + 1)?;

assert_eq!(u_pos, i_pos.unsigned_abs());
assert_eq!(u_pos, i_neg.unsigned_abs());
assert_eq!(u_max, i_min.unsigned_abs());
# Some(())
# }
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
