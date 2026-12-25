# Float types: `powf`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `powf`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn powf(self, n: f64) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.0.0.

For all these types:

Raises a number to a floating point power.

Note that this function is special in that it can return non-NaN results for NaN inputs. For
example, `f64::powf(f64::NAN, 0.0)` returns `1.0`. However, if an input is a *signaling*
NaN, then the result is non-deterministically either a NaN or the result that the
corresponding quiet NaN would produce.

### Unspecified precision

For `f16` and `f128`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

For `f32` and `f64`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

### Examples

For `f64`:

```rust
let x = 2.0_f64;
let abs_difference = (x.powf(2.0) - (x * x)).abs();
assert!(abs_difference <= 1e-14);

assert_eq!(f64::powf(1.0, f64::NAN), 1.0);
assert_eq!(f64::powf(f64::NAN, 0.0), 1.0);
assert_eq!(f64::powf(0.0, 0.0), 1.0);
```

Examples for [`f16`, `f32` and `f128`](powf-examples.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f16.rs#L52), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L330), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L330), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L52).
