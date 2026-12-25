# `NonZero` integers: `count_ones`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn count_ones(self) -> NonZero<u32>
```

`impl NonZero<i64>`. Stable since 1.86.0; const since 1.86.0.

Returns the number of ones in the binary representation of `self`.

## Examples

```rust
# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let a = NonZero::<i64>::new(0b100_0000)?;
let b = NonZero::<i64>::new(0b100_0011)?;

assert_eq!(a.count_ones(), NonZero::new(1)?);
assert_eq!(b.count_ones(), NonZero::new(3)?);
# Some(())
# }
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
