# `NonZero` unsigned integers: `unchecked_add`

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

## `unchecked_add`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const unsafe fn unchecked_add(self, other: u64) -> Self
```

`impl NonZero<u64>`. Nightly-only: `nonzero_ops`.

Adds an unsigned integer to a non-zero value,
assuming overflow cannot occur.
Overflow is unchecked, and it is undefined behavior to overflow
*even if the result would wrap to a non-zero value*.

### Safety

This results in undefined behavior when
`self + rhs > u64::MAX`.

### Examples

```rust
#![feature(nonzero_ops)]

# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let one = NonZero::new(1u64)?;
let two = NonZero::new(2u64)?;

assert_eq!(two, unsafe { one.unchecked_add(1) });
# Some(())
# }
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2459).
