# Float types: `is_finite`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `is_finite`

```rust
#[must_use]
pub const fn is_finite(self) -> bool
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`; const is nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.0.0; const since 1.83.0.

For all these types:

Returns `true` if this number is neither infinite nor NaN.

For `f64`:

```rust
let f = 7.0f64;
let inf: f64 = f64::INFINITY;
let neg_inf: f64 = f64::NEG_INFINITY;
let nan: f64 = f64::NAN;

assert!(f.is_finite());

assert!(!nan.is_finite());
assert!(!inf.is_finite());
assert!(!neg_inf.is_finite());
```

Examples for [`f16`, `f32` and `f128`](is-finite-examples.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L436), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L667), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L666), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L440).
