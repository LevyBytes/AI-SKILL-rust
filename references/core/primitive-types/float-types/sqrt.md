# Float types: `sqrt`

Written out for `f16`; `f128` reads its own name there. A line that names types limits what follows to them.

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn sqrt(self) -> f16
```

`impl f16`. Nightly-only: `f16`.

Returns the square root of a number.

Returns NaN if `self` is a negative number other than `-0.0`.

## Precision

The result of this operation is guaranteed to be the rounded
infinite-precision result. It is specified by IEEE 754 as `squareRoot`
and guaranteed not to change.

## Examples

For `f16`:

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

let positive = 4.0_f16;
let negative = -4.0_f16;
let negative_zero = -0.0_f16;

assert_eq!(positive.sqrt(), 2.0);
assert!(negative.sqrt().is_nan());
assert!(negative_zero.sqrt() == negative_zero);
# }
```

For `f128`:

```rust
#![feature(f128)]
# #[cfg(any(miri, target_has_reliable_f128_math))] { // Miri uses softfloats, always works

let positive = 4.0_f128;
let negative = -4.0_f128;
let negative_zero = -0.0_f128;

assert_eq!(positive.sqrt(), 2.0);
assert!(negative.sqrt().is_nan());
assert!(negative_zero.sqrt() == negative_zero);
# }
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L2135), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L2149).
