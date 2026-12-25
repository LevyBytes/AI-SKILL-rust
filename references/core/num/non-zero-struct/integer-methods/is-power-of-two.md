# `NonZero` unsigned integers: `is_power_of_two`

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

```rust
#[must_use]
pub const fn is_power_of_two(self) -> bool
```

`impl NonZero<u64>`. Stable since 1.59.0; const since 1.59.0.

Returns `true` if and only if `self == (1 << k)` for some `k`.

On many architectures, this function can perform better than `is_power_of_two()`
on the underlying integer type, as special handling of zero can be avoided.

## Examples

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let eight = NonZero::new(8u64)?;
assert!(eight.is_power_of_two());
let ten = NonZero::new(10u64)?;
assert!(!ten.is_power_of_two());
# Some(())
# }
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2459).
