# `NonZero` unsigned integers: `div_ceil`

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn div_ceil(self, rhs: Self) -> Self
```

`impl NonZero<u64>`. Stable since 1.92.0; const since 1.92.0.

Calculates the quotient of `self` and `rhs`, rounding the result towards positive infinity.

The result is guaranteed to be non-zero.

## Examples

```rust
# use std::num::NonZero;
let one = NonZero::new(1u64).unwrap();
let max = NonZero::new(u64::MAX).unwrap();
assert_eq!(one.div_ceil(max), one);

let two = NonZero::new(2u64).unwrap();
let three = NonZero::new(3u64).unwrap();
assert_eq!(three.div_ceil(two), two);
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2459).
