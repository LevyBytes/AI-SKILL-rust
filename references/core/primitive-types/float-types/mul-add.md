# Float types: `mul_add`

Written out for `f16`; `f128` reads its own name there. A line that names types limits what follows to them.

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub const fn mul_add(self, a: f16, b: f16) -> f16
```

`impl f16`. Nightly-only: `f16`.

Fused multiply-add. Computes `(self * a) + b` with only one rounding
error, yielding a more accurate result than an unfused multiply-add.

Using `mul_add` *may* be more performant than an unfused multiply-add if
the target architecture has a dedicated `fma` CPU instruction. However,
this is not always true, and will be heavily dependant on designing
algorithms with specific target hardware in mind.

## Precision

The result of this operation is guaranteed to be the rounded
infinite-precision result. It is specified by IEEE 754 as
`fusedMultiplyAdd` and guaranteed not to change.

## Examples

For `f16`:

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

let m = 10.0_f16;
let x = 4.0_f16;
let b = 60.0_f16;

assert_eq!(m.mul_add(x, b), 100.0);
assert_eq!(m * x + b, 100.0);

let one_plus_eps = 1.0_f16 + f16::EPSILON;
let one_minus_eps = 1.0_f16 - f16::EPSILON;
let minus_one = -1.0_f16;

// The exact result (1 + eps) * (1 - eps) = 1 - eps * eps.
assert_eq!(one_plus_eps.mul_add(one_minus_eps, minus_one), -f16::EPSILON * f16::EPSILON);
// Different rounding with the non-fused multiply and add.
assert_eq!(one_plus_eps * one_minus_eps + minus_one, 0.0);
# }
```

For `f128`:

```rust
#![feature(f128)]
# #[cfg(any(miri, target_has_reliable_f128_math))] { // Miri uses softfloats, always works

let m = 10.0_f128;
let x = 4.0_f128;
let b = 60.0_f128;

assert_eq!(m.mul_add(x, b), 100.0);
assert_eq!(m * x + b, 100.0);

let one_plus_eps = 1.0_f128 + f128::EPSILON;
let one_minus_eps = 1.0_f128 - f128::EPSILON;
let minus_one = -1.0_f128;

// The exact result (1 + eps) * (1 - eps) = 1 - eps * eps.
assert_eq!(one_plus_eps.mul_add(one_minus_eps, minus_one), -f128::EPSILON * f128::EPSILON);
// Different rounding with the non-fused multiply and add.
assert_eq!(one_plus_eps * one_minus_eps + minus_one, 0.0);
# }
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L1982), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L1996).
