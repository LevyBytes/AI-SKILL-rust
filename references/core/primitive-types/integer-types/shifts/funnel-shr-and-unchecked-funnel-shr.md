# Unsigned integer types: right shift across two joined values with `funnel_shr` and `unchecked_funnel_shr`

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

## `funnel_shr`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn funnel_shr(self, right: Self, n: u32) -> Self
```

`impl u64`. Nightly-only: `funnel_shifts`; const is nightly-only: `funnel_shifts`.

Performs a right funnel shift.

This operation can be thought of as concatenating `self` and `right` into an
integer twice the size of
`u64`,
performing a right shift by `n`, and returning the **right half** of the result.

The name comes from "funneling" a wider integer to a narrower integer.

### Panics

#### Overflow behavior

If overflow checks are enabled (default in debug mode), this function will panic if `n`
is greater than or equal to the number of bits in `self`. If overflow checks are
disabled (default in release mode), there is no panic; instead, the value is shifted
by `n % Self::BITS`.

### Examples

For `u64` and `usize`:

```rust
#![feature(funnel_shifts)]

let a = 0x0aa00000000006e1_u64;
let b = 0x2fe78e45983acd98_u64;

assert_eq!(a.funnel_shr(b, 12), 0x6e12fe78e45983ac);

// Using zeros as the left operand acts as a normal shift right
assert_eq!(0_u64.funnel_shr(a, 12), a >> 12);

// Shifting by 0 returns `right` unchanged
assert_eq!(b.funnel_shr(a, 0), a);

// Using the same value as the right operand acts as a rotate
assert_eq!(a.funnel_shr(a, 12), a.rotate_right(12));
```

For all these types:

Note that while `funnel_shr` can act as a rotate, it does not allow for
rotating by an unbounded amount like [`rotate_right`](../bit-operations/rotate-left-and-rotate-right.md#rotate_right) does:

```rust,should_panic
#![feature(funnel_shifts)]
# #![feature(cfg_overflow_checks)]
# #[cfg(overflow_checks)] {

let a = u64::MAX;
// Okay
let _ = a.rotate_right(u64::BITS);
// Panics (only when overflow checks are enabled)
let _ = a.funnel_shr(a, u64::BITS);
# }
# #[cfg(not(overflow_checks))] panic!("fulfill should_panic");
```

## `unchecked_funnel_shr`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const unsafe fn unchecked_funnel_shr(self, right: Self, n: u32) -> Self
```

`impl u64`. Nightly-only: `funnel_shifts`; const is nightly-only: `funnel_shifts`.

Unchecked funnel shift right.

### Safety

This results in undefined behavior if `n` is greater than or equal to
`u64::BITS`,
i.e. when [`funnel_shr`](#funnel_shr) would panic.

Examples for [`u8`, `u16`, `u32` and `u128`](funnel-shr-and-unchecked-funnel-shr-examples.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
