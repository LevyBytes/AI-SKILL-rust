# Float types: `powi`

Written out for `f16`; `f128` reads its own name there. A line that names types limits what follows to them.

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn powi(self, n: i32) -> f16
```

`impl f16`. Nightly-only: `f16`.

Raises a number to an integer power.

Using this function is generally faster than using `powf`.
It might have a different sequence of rounding operations than `powf`,
so the results are not guaranteed to agree.

Note that this function is special in that it can return non-NaN results for NaN inputs. For
example, `f16::powi(f16::NAN, 0)` returns `1.0`. However, if an input is a *signaling*
NaN, then the result is non-deterministically either a NaN or the result that the
corresponding quiet NaN would produce.

## Unspecified precision

[Precision varies by platform, Rust version and call](../../../std/primitive-types/float-types/ln.md#unspecified-precision).

## Examples

For `f16`:

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16_math)] {

let x = 2.0_f16;
let abs_difference = (x.powi(2) - (x * x)).abs();
assert!(abs_difference <= 0.1);

assert_eq!(f16::powi(f16::NAN, 0), 1.0);
assert_eq!(f16::powi(0.0, 0), 1.0);
# }
```

For `f128`:

```rust
#![feature(f128)]
# #[cfg(target_has_reliable_f128_math)] {

let x = 2.0_f128;
let abs_difference = (x.powi(2) - (x * x)).abs();
assert!(abs_difference <= 1e-9);

assert_eq!(f128::powi(f128::NAN, 0), 1.0);
assert_eq!(f128::powi(0.0, 0), 1.0);
# }
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L2101), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L2115).
