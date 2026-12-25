# Float types: `maximum` and `minimum`, which propagate NaN

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `maximum`

```rust
#[must_use = "this returns the result of the comparison, without modifying either input"]
pub const fn maximum(self, other: f64) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Nightly-only: `float_minimum_maximum`.

For all these types:

Returns the maximum of the two numbers, propagating NaN.

If at least one of the arguments is NaN, the return value is NaN, with the bit pattern
picked using the usual [rules for arithmetic operations](../nan-bit-patterns.md#nan-bit-patterns). Furthermore,
`-0.0` is considered to be less than `+0.0`, making this function fully deterministic for
non-NaN inputs.

This is in contrast to [`f64::max`](max-and-min.md#max) which only returns NaN when *both* arguments are NaN,
and which does not reliably order `-0.0` and `+0.0`.

This follows the IEEE 754-2019 semantics for `maximum`.

For `f64`:

```rust
#![feature(float_minimum_maximum)]
let x = 1.0_f64;
let y = 2.0_f64;

assert_eq!(x.maximum(y), y);
assert!(x.maximum(f64::NAN).is_nan());
```

## `minimum`

```rust
#[must_use = "this returns the result of the comparison, without modifying either input"]
pub const fn minimum(self, other: f64) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Nightly-only: `float_minimum_maximum`.

For all these types:

Returns the minimum of the two numbers, propagating NaN.

If at least one of the arguments is NaN, the return value is NaN, with the bit pattern
picked using the usual [rules for arithmetic operations](../nan-bit-patterns.md#nan-bit-patterns). Furthermore,
`-0.0` is considered to be less than `+0.0`, making this function fully deterministic for
non-NaN inputs.

This is in contrast to [`f64::min`](max-and-min.md#min) which only returns NaN when *both* arguments are NaN,
and which does not reliably order `-0.0` and `+0.0`.

This follows the IEEE 754-2019 semantics for `minimum`.

For `f64`:

```rust
#![feature(float_minimum_maximum)]
let x = 1.0_f64;
let y = 2.0_f64;

assert_eq!(x.minimum(y), x);
assert!(x.minimum(f64::NAN).is_nan());
```

Examples for [`f16`, `f32` and `f128`](maximum-and-minimum-examples.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L920), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L1112), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1112), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L924).
