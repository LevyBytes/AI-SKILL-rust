# Float types: `is_subnormal` and `is_normal`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `is_subnormal`

```rust
#[must_use]
pub const fn is_subnormal(self) -> bool
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.53.0; const since 1.83.0.

For all these types:

Returns `true` if the number is [subnormal](https://en.wikipedia.org/wiki/Denormal_number).

For `f64`:

```rust
let min = f64::MIN_POSITIVE; // 2.2250738585072014e-308_f64
let max = f64::MAX;
let lower_than_min = 1.0e-308_f64;
let zero = 0.0_f64;

assert!(!min.is_subnormal());
assert!(!max.is_subnormal());

assert!(!zero.is_subnormal());
assert!(!f64::NAN.is_subnormal());
assert!(!f64::INFINITY.is_subnormal());
// Values between `0` and `min` are Subnormal.
assert!(lower_than_min.is_subnormal());
```

## `is_normal`

```rust
#[must_use]
pub const fn is_normal(self) -> bool
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.0.0; const since 1.83.0.

For `f16` and `f128`:

Returns `true` if the number is neither zero, infinite, [subnormal](https://en.wikipedia.org/wiki/Denormal_number), or NaN.

For `f32` and `f64`:

Returns `true` if the number is neither zero, infinite,
[subnormal](https://en.wikipedia.org/wiki/Denormal_number), or NaN.

For `f64`:

```rust
let min = f64::MIN_POSITIVE; // 2.2250738585072014e-308f64
let max = f64::MAX;
let lower_than_min = 1.0e-308_f64;
let zero = 0.0f64;

assert!(min.is_normal());
assert!(max.is_normal());

assert!(!zero.is_normal());
assert!(!f64::NAN.is_normal());
assert!(!f64::INFINITY.is_normal());
// Values between `0` and `min` are Subnormal.
assert!(!lower_than_min.is_normal());
```

Examples for other types: [`f16` and `f32`](is-subnormal-and-is-normal-examples-f16-to-f32.md), [`f128`](is-subnormal-and-is-normal-examples-f128.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L519), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L743), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L742), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L524).
