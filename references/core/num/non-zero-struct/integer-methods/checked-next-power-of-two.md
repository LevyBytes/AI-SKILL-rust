# `NonZero` unsigned integers: `checked_next_power_of_two`

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn checked_next_power_of_two(self) -> Option<Self>
```

`impl NonZero<u64>`. Stable since 1.64.0; const since 1.64.0.

Returns the smallest power of two greater than or equal to `self`.
Checks for overflow and returns [`None`](../../../option/option-enum/option-enum.md)
if the next power of two is greater than the type’s maximum value.
As a consequence, the result cannot wrap to zero.

## Examples

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let two = NonZero::new(2u64)?;
let three = NonZero::new(3u64)?;
let four = NonZero::new(4u64)?;
let max = NonZero::new(u64::MAX)?;

assert_eq!(Some(two), two.checked_next_power_of_two() );
assert_eq!(Some(four), three.checked_next_power_of_two() );
assert_eq!(None, max.checked_next_power_of_two() );
# Some(())
# }
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2459).
