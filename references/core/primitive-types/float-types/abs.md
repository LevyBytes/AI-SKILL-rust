# Float types: `abs`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

For `f16` and `f128`:

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub const fn abs(self) -> Self
```

For `f32` and `f64`:

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub const fn abs(self) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`; const is nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.0.0; const since 1.85.0.

For all these types:

Computes the absolute value of `self`.

This function always returns the precise result.

## Examples

For `f16` and `f128`:

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

let x = 3.5_f16;
let y = -3.5_f16;

assert_eq!(x.abs(), x);
assert_eq!(y.abs(), -y);

assert!(f16::NAN.abs().is_nan());
# }
```

For `f32` and `f64`:

```rust
let x = 3.5_f64;
let y = -3.5_f64;

assert_eq!(x.abs(), x);
assert_eq!(y.abs(), -y);

assert!(f64::NAN.abs().is_nan());
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L1601), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L1766), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1744), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L1615).
