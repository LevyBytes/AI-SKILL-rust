# Float types: `next_up`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `next_up`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub const fn next_up(self) -> Self
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.86.0; const since 1.86.0.

For all these types:

Returns the least number greater than `self`.

Let `TINY` be the smallest representable positive `f64`. Then,

 - if `self.is_nan()`, this returns `self`;
 - if `self` is [`NEG_INFINITY`](constants/nan-infinity-and-neg-infinity.md#neg_infinity), this returns [`MIN`](constants/min-and-min-positive.md#min);
 - if `self` is `-TINY`, this returns -0.0;
 - if `self` is -0.0 or +0.0, this returns `TINY`;
 - if `self` is [`MAX`](constants/max.md#max) or [`INFINITY`](constants/nan-infinity-and-neg-infinity.md#infinity), this returns [`INFINITY`](constants/nan-infinity-and-neg-infinity.md#infinity);
 - otherwise the unique least value greater than `self` is returned.

The identity `x.next_up() == -(-x).next_down()` holds for all non-NaN `x`. When `x`
is finite `x == x.next_up().next_down()` also holds.

For `f64`:

```rust
// f64::EPSILON is the difference between 1.0 and the next number up.
assert_eq!(1.0f64.next_up(), 1.0 + f64::EPSILON);
// But not for most numbers.
assert!(0.1f64.next_up() < 0.1 + f64::EPSILON);
assert_eq!(9007199254740992f64.next_up(), 9007199254740994.0);
```

For all these types:

This operation corresponds to IEEE-754 `nextUp`.

Examples for [`f16`, `f32` and `f128`](next-up-examples.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L677), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L890), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L889), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L679).
