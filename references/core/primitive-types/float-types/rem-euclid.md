# Float types: `rem_euclid`

Written out for `f16`; `f128` reads its own name there. A line that names types limits what follows to them.

## `rem_euclid`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn rem_euclid(self, rhs: f16) -> f16
```

`impl f16`. Nightly-only: `f16`.

Calculates the least nonnegative remainder of `self` when
divided by `rhs`.

In particular, the return value `r` satisfies `0.0 <= r < rhs.abs()` in
most cases. However, due to a floating point round-off error it can
result in `r == rhs.abs()`, violating the mathematical definition, if
`self` is much smaller than `rhs.abs()` in magnitude and `self < 0.0`.
This result is not an element of the function's codomain, but it is the
closest floating point number in the real numbers and thus fulfills the
property `self == self.div_euclid(rhs) * rhs + self.rem_euclid(rhs)`
approximately.

### Precision

The result of this operation is guaranteed to be the rounded
infinite-precision result.

### Examples

For `f16`:

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

let a: f16 = 7.0;
let b = 4.0;
assert_eq!(a.rem_euclid(b), 3.0);
assert_eq!((-a).rem_euclid(b), 1.0);
assert_eq!(a.rem_euclid(-b), 3.0);
assert_eq!((-a).rem_euclid(-b), 1.0);
// limitation due to round-off error
assert!((-f16::EPSILON).rem_euclid(3.0) != 0.0);
# }
```

For `f128`:

```rust
#![feature(f128)]
# #[cfg(any(miri, target_has_reliable_f128_math))] { // Miri uses softfloats, always works

let a: f128 = 7.0;
let b = 4.0;
assert_eq!(a.rem_euclid(b), 3.0);
assert_eq!((-a).rem_euclid(b), 1.0);
assert_eq!(a.rem_euclid(-b), 3.0);
assert_eq!((-a).rem_euclid(-b), 1.0);
// limitation due to round-off error
assert!((-f128::EPSILON).rem_euclid(3.0) != 0.0);
# }
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L2016), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L2030).
