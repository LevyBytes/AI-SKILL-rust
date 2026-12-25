# Unsigned integer types: `unchecked_disjoint_bitor`

Written out for `u64`; every other unsigned type reads its own name there. A line that names types limits what follows to them.

```rust
pub const unsafe fn unchecked_disjoint_bitor(self, other: Self) -> Self
```

`impl u64`. Nightly-only: `disjoint_bitor`; const is nightly-only: `disjoint_bitor`.

Same value as `self | other`, but UB if any bit position is set in both inputs.

This is a situational micro-optimization for places where you'd rather
use addition on some platforms and bitwise or on other platforms, based
on exactly which instructions combine better with whatever else you're
doing.  Note that there's no reason to bother using this for places
where it's clear from the operations involved that they can't overlap.
For example, if you're combining `u16`s into a `u32` with
`((a as u32) << 16) | (b as u32)`, that's fine, as the backend will
know those sides of the `|` are disjoint without needing help.

## Examples

```rust
#![feature(disjoint_bitor)]

// SAFETY: `1` and `4` have no bits in common.
unsafe {
    assert_eq!(1_u64.unchecked_disjoint_bitor(4), 5);
}
```

## Safety

Requires that `(self & other) == 0`, otherwise it's immediate UB.

Equivalently, requires that `(self | other) == (self + other)`.

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L590).
