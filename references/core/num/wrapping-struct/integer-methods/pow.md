# `Wrapping` integers: `pow`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub fn pow(self, exp: u32) -> Self
```

`impl Wrapping<i64>`. Nightly-only: `wrapping_int_impl`.

Raises self to the power of `exp`, using exponentiation by squaring.

## Examples

Basic usage:

```rust
#![feature(wrapping_int_impl)]
use std::num::Wrapping;

assert_eq!(Wrapping(3i64).pow(4), Wrapping(81));
```

Results that are too large are wrapped:

```rust
#![feature(wrapping_int_impl)]
use std::num::Wrapping;

assert_eq!(Wrapping(3i8).pow(5), Wrapping(-13));
assert_eq!(Wrapping(3i8).pow(6), Wrapping(-39));
```

Source: [`wrapping.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/wrapping.rs#L940).
