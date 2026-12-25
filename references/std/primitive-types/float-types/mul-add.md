# Float types: fused multiply-add with `mul_add`

Written out for `f64`; `f32` reads its own name there. A line that names types limits what follows to them.

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub const fn mul_add(self, a: f64, b: f64) -> f64
```

`impl f64`. Stable since 1.0.0; const since 1.94.0.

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

```rust
let m = 10.0_f64;
let x = 4.0_f64;
let b = 60.0_f64;

assert_eq!(m.mul_add(x, b), 100.0);
assert_eq!(m * x + b, 100.0);

let one_plus_eps = 1.0_f64 + f64::EPSILON;
let one_minus_eps = 1.0_f64 - f64::EPSILON;
let minus_one = -1.0_f64;

// The exact result (1 + eps) * (1 - eps) = 1 - eps * eps.
assert_eq!(one_plus_eps.mul_add(one_minus_eps, minus_one), -f64::EPSILON * f64::EPSILON);
// Different rounding with the non-fused multiply and add.
assert_eq!(one_plus_eps * one_minus_eps + minus_one, 0.0);
```

Source: [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L228), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L228).
