# Float types: `signum`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub const fn signum(self) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`; const is nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.0.0; const since 1.85.0.

For all these types:

Returns a number that represents the sign of `self`.

- `1.0` if the number is positive, `+0.0` or `INFINITY`
- `-1.0` if the number is negative, `-0.0` or `NEG_INFINITY`
- NaN if the number is NaN

## Examples

For `f16` and `f128`:

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

let f = 3.5_f16;

assert_eq!(f.signum(), 1.0);
assert_eq!(f16::NEG_INFINITY.signum(), -1.0);

assert!(f16::NAN.signum().is_nan());
# }
```

For `f32` and `f64`:

```rust
let f = 3.5_f64;

assert_eq!(f.signum(), 1.0);
assert_eq!(f64::NEG_INFINITY.signum(), -1.0);

assert!(f64::NAN.signum().is_nan());
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L1629), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L1790), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1768), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L1643).
