# Float types: `fract`

Written out for `f16`; `f128` reads its own name there. A line that names types limits what follows to them.

## `fract`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub const fn fract(self) -> f16
```

`impl f16`. Nightly-only: `f16`; const is nightly-only: `f16`.

Returns the fractional part of `self`.

This function always returns the precise result.

### Examples

For `f16`:

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

let x = 3.6_f16;
let y = -3.6_f16;
let abs_difference_x = (x.fract() - 0.6).abs();
let abs_difference_y = (y.fract() - (-0.6)).abs();

assert!(abs_difference_x <= f16::EPSILON);
assert!(abs_difference_y <= f16::EPSILON);
# }
```

For `f128`:

```rust
#![feature(f128)]
# #[cfg(any(miri, target_has_reliable_f128_math))] { // Miri uses softfloats, always works

let x = 3.6_f128;
let y = -3.6_f128;
let abs_difference_x = (x.fract() - 0.6).abs();
let abs_difference_y = (y.fract() - (-0.6)).abs();

assert!(abs_difference_x <= f128::EPSILON);
assert!(abs_difference_y <= f128::EPSILON);
# }
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L1908), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L1922).
