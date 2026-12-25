# Integer types: `div_exact`, unsigned types

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

## `div_exact`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn div_exact(self, rhs: Self) -> Option<Self>
```

`impl u64`. Nightly-only: `exact_div`.

Integer division without remainder. Computes `self / rhs`, returning `None` if `self % rhs != 0`.

### Panics

This function will panic  if `rhs == 0`.

### Examples

```rust
#![feature(exact_div)]
assert_eq!(64u64.div_exact(2), Some(32));
assert_eq!(64u64.div_exact(32), Some(2));
assert_eq!(65u64.div_exact(2), None);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
