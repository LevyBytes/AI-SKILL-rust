# `NonZero` unsigned integers: `midpoint`

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn midpoint(self, rhs: Self) -> Self
```

`impl NonZero<u64>`. Stable since 1.85.0; const since 1.85.0.

Calculates the midpoint (average) between `self` and `rhs`.

`midpoint(a, b)` is `(a + b) >> 1` as if it were performed in a
sufficiently-large signed integral type. This implies that the result is
always rounded towards negative infinity and that no overflow will ever occur.

## Examples

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let one = NonZero::new(1u64)?;
let two = NonZero::new(2u64)?;
let four = NonZero::new(4u64)?;

assert_eq!(one.midpoint(four), two);
assert_eq!(four.midpoint(one), two);
# Some(())
# }
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2459).
