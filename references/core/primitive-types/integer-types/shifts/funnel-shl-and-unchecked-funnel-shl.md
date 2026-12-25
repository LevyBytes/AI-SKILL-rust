# Unsigned integer types: left shift across two joined values with `funnel_shl` and `unchecked_funnel_shl`

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

## `funnel_shl`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn funnel_shl(self, right: Self, n: u32) -> Self
```

`impl u64`. Nightly-only: `funnel_shifts`; const is nightly-only: `funnel_shifts`.

Performs a left funnel shift.

This operation can be thought of as concatenating `self` and `right` into an
integer twice the size of
`u64`,
performing a left shift by `n`, and returning the **left half** of the result.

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

assert_eq!(a.funnel_shl(b, 12), 0x00000000006e12fe);

// Using zeros as the right operand acts as a normal shift left
assert_eq!(a.funnel_shl(0, 12), a << 12);

// Shifting by 0 returns `self` unchanged
assert_eq!(a.funnel_shl(b, 0), a);

// Using the same value as the right operand acts as a rotate
assert_eq!(a.funnel_shl(a, 12), a.rotate_left(12));
```

For all these types:

Note that while `funnel_shl` can act as a rotate, it does not allow for
rotating by an unbounded amount like [`rotate_left`](../bit-operations/rotate-left-and-rotate-right.md#rotate_left) does:

```rust,should_panic
#![feature(funnel_shifts)]
# #![feature(cfg_overflow_checks)]
# #[cfg(overflow_checks)] {

let a = u64::MAX;
// Okay
let _ = a.rotate_left(u64::BITS);
// Panics (only when overflow checks are enabled)
let _ = a.funnel_shl(a, u64::BITS);
# }
# #[cfg(not(overflow_checks))] panic!("fulfill should_panic");
```

## `unchecked_funnel_shl`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const unsafe fn unchecked_funnel_shl(self, right: Self, n: u32) -> Self
```

`impl u64`. Nightly-only: `funnel_shifts`; const is nightly-only: `funnel_shifts`.

Unchecked funnel shift left.

### Safety

This results in undefined behavior if `n` is greater than or equal to
`u64::BITS`,
i.e. when [`funnel_shl`](#funnel_shl) would panic.

Examples for [`u8`, `u16`, `u32` and `u128`](funnel-shl-and-unchecked-funnel-shl-examples.md).

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
