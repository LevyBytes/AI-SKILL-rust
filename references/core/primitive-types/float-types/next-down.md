# Float types: `next_down`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `next_down`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub const fn next_down(self) -> Self
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.86.0; const since 1.86.0.

For all these types:

Returns the greatest number less than `self`.

Let `TINY` be the smallest representable positive `f64`. Then,

 - if `self.is_nan()`, this returns `self`;
 - if `self` is [`INFINITY`](constants/nan-infinity-and-neg-infinity.md#infinity), this returns [`MAX`](constants/max.md#max);
 - if `self` is `TINY`, this returns 0.0;
 - if `self` is -0.0 or +0.0, this returns `-TINY`;
 - if `self` is [`MIN`](constants/min-and-min-positive.md#min) or [`NEG_INFINITY`](constants/nan-infinity-and-neg-infinity.md#neg_infinity), this returns [`NEG_INFINITY`](constants/nan-infinity-and-neg-infinity.md#neg_infinity);
 - otherwise the unique greatest value less than `self` is returned.

The identity `x.next_down() == -(-x).next_up()` holds for all non-NaN `x`. When `x`
is finite `x == x.next_down().next_up()` also holds.

For `f16` and `f128`:

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

let x = 1.0f16;
// Clamp value into range [0, 1).
let clamped = x.clamp(0.0, 1.0f16.next_down());
assert!(clamped < 1.0);
assert_eq!(clamped.next_up(), 1.0);
# }
```

For `f32` and `f64`:

```rust
let x = 1.0f64;
// Clamp value into range [0, 1).
let clamped = x.clamp(0.0, 1.0f64.next_down());
assert!(clamped < 1.0);
assert_eq!(clamped.next_up(), 1.0);
```

For all these types:

This operation corresponds to IEEE-754 `nextDown`.

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L677), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L890), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L889), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L679).
