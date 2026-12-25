# Integer types: reversible right shift with `shr_exact` and `unchecked_shr_exact`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `shr_exact`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn shr_exact(self, rhs: u32) -> Option<i64>
```

`impl i64`. Nightly-only: `exact_bitshifts`.

Exact shift right. Computes `self >> rhs` as long as it can be reversed losslessly.

Returns `None` if any non-zero bits would be shifted out or if `rhs` >=
`i64::BITS`.
Otherwise, returns `Some(self >> rhs)`.

### Examples

```rust
#![feature(exact_bitshifts)]

assert_eq!(0x10i64.shr_exact(4), Some(0x1));
assert_eq!(0x10i64.shr_exact(5), None);
```

## `unchecked_shr_exact`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const unsafe fn unchecked_shr_exact(self, rhs: u32) -> i64
```

`impl i64`. Nightly-only: `exact_bitshifts`.

Unchecked exact shift right. Computes `self >> rhs`, assuming the operation can be
losslessly reversed and `rhs` cannot be larger than
`i64::BITS`.

### Safety

This results in undefined behavior when `rhs > self.trailing_zeros() || rhs >= i64::BITS`
i.e. when
[`i64::shr_exact`](#shr_exact)
would return `None`.

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
