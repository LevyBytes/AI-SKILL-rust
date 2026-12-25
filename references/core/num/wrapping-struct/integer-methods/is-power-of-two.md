# `Wrapping` unsigned integers: `is_power_of_two`

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

```rust
#[must_use]
pub fn is_power_of_two(self) -> bool
```

`impl Wrapping<u64>`. Nightly-only: `wrapping_int_impl`.

Returns `true` if and only if `self == 2^k` for some `k`.

## Examples

Basic usage:

```rust
#![feature(wrapping_int_impl)]
use std::num::Wrapping;

assert!(Wrapping(16u64).is_power_of_two());
assert!(!Wrapping(10u64).is_power_of_two());
```

Source: [`wrapping.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/wrapping.rs#L1142).
