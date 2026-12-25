# Integer types: reversible left shift with `shl_exact` and `unchecked_shl_exact`

Written out for `i64`; every other integer type reads its own name there. A line that names types limits what follows to them.

## `shl_exact`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn shl_exact(self, rhs: u32) -> Option<i64>
```

`impl i64`. Nightly-only: `exact_bitshifts`.

Exact shift left. Computes `self << rhs` as long as it can be reversed losslessly.

For the signed types:

Returns `None` if any bits that would be shifted out differ from the resulting sign bit
or if `rhs` >=
`i64::BITS`.
Otherwise, returns `Some(self << rhs)`.

For the unsigned types:

Returns `None` if any non-zero bits would be shifted out or if `rhs` >=
`u64::BITS`.
Otherwise, returns `Some(self << rhs)`.

### Examples

For the signed types:

```rust
#![feature(exact_bitshifts)]

assert_eq!(0x1i64.shl_exact(4), Some(0x10));
assert_eq!(0x1i64.shl_exact(i64::BITS - 2), Some(1 << i64::BITS - 2));
assert_eq!(0x1i64.shl_exact(i64::BITS - 1), None);
assert_eq!((-0x2i64).shl_exact(i64::BITS - 2), Some(-0x2 << i64::BITS - 2));
assert_eq!((-0x2i64).shl_exact(i64::BITS - 1), None);
```

For the unsigned types:

```rust
#![feature(exact_bitshifts)]

assert_eq!(0x1u64.shl_exact(4), Some(0x10));
assert_eq!(0x1u64.shl_exact(129), None);
```

## `unchecked_shl_exact`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const unsafe fn unchecked_shl_exact(self, rhs: u32) -> i64
```

`impl i64`. Nightly-only: `exact_bitshifts`.

For the signed types:

Unchecked exact shift left. Computes `self << rhs`, assuming the operation can be
losslessly reversed and `rhs` cannot be larger than
`i64::BITS`.

For the unsigned types:

Unchecked exact shift left. Computes `self << rhs`, assuming the operation can be
losslessly reversed `rhs` cannot be larger than
`u64::BITS`.

### Safety

For the signed types:

This results in undefined behavior when `rhs >= self.leading_zeros() && rhs >= self.leading_ones()` i.e. when
[`i64::shl_exact`](#shl_exact)
would return `None`.

For the unsigned types:

This results in undefined behavior when `rhs > self.leading_zeros() || rhs >= u64::BITS`
i.e. when
[`u64::shl_exact`](#shl_exact)
would return `None`.

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
