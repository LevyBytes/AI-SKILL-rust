# Signed integer types: `clamp_magnitude` to a symmetric range

Written out for `i64`; every other signed type reads its own name there. A line that names types limits what follows to them.

`u64` stands for the unsigned type of the same size.

```rust
#[must_use = "this returns the clamped value and does not modify the original"]
pub fn clamp_magnitude(self, limit: u64) -> Self
```

`impl i64`. Nightly-only: `clamp_magnitude`.

Clamps this number to a symmetric range centred around zero.

The method clamps the number's magnitude (absolute value) to be at most `limit`.

This is functionally equivalent to `self.clamp(-limit, limit)`, but is more
explicit about the intent.

## Examples

```rust
#![feature(clamp_magnitude)]
assert_eq!(120i64.clamp_magnitude(100), 100);
assert_eq!(-120i64.clamp_magnitude(100), -100);
assert_eq!(80i64.clamp_magnitude(100), 80);
assert_eq!(-80i64.clamp_magnitude(100), -80);
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L383).
