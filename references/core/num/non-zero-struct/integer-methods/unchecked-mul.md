# `NonZero` integers: `unchecked_mul`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `unchecked_mul`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const unsafe fn unchecked_mul(self, other: Self) -> Self
```

`impl NonZero<i64>`. Nightly-only: `nonzero_ops`.

Multiplies two non-zero integers together,
assuming overflow cannot occur.
Overflow is unchecked, and it is undefined behavior to overflow
*even if the result would wrap to a non-zero value*.

### Safety

For the signed types:

This results in undefined behavior when
`self * rhs > i64::MAX`, or `self * rhs < i64::MIN`.

For the unsigned types:

This results in undefined behavior when
`self * rhs > u64::MAX`.

### Examples

```rust
#![feature(nonzero_ops)]

# use std::num::NonZero;
#
# fn main() { test().unwrap(); }
# fn test() -> Option<()> {
let two = NonZero::new(2i64)?;
let four = NonZero::new(4i64)?;

assert_eq!(four, unsafe { two.unchecked_mul(two) });
# Some(())
# }
```

Source: [`nonzero.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/nonzero.rs#L2558).
