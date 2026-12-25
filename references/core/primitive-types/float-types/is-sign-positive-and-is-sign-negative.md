# Float types: `is_sign_positive` and `is_sign_negative`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `is_sign_positive`

```rust
#[must_use]
pub const fn is_sign_positive(self) -> bool
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.0.0; const since 1.83.0.

For all these types:

Returns `true` if `self` has a positive sign, including `+0.0`, NaNs with
positive sign bit and positive infinity.

Note that IEEE 754 doesn't assign any meaning to the sign bit in case of
a NaN, and as Rust doesn't guarantee that the bit pattern of NaNs are
conserved over arithmetic operations, the result of `is_sign_positive` on
a NaN might produce an unexpected or non-portable result. See the [specification
of NaN bit patterns](nan-bit-patterns.md#nan-bit-patterns) for more info. Use `self.signum() == 1.0`
if you need fully portable behavior (will return NaN for all NaNs).

For `f32` and `f64`:

```rust
let f = 7.0_f64;
let g = -7.0_f64;

assert!(f.is_sign_positive());
assert!(!g.is_sign_positive());
```

## `is_sign_negative`

```rust
#[must_use]
pub const fn is_sign_negative(self) -> bool
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.0.0; const since 1.83.0.

For all these types:

Returns `true` if `self` has a negative sign, including `-0.0`, NaNs with
negative sign bit and negative infinity.

Note that IEEE 754 doesn't assign any meaning to the sign bit in case of
a NaN, and as Rust doesn't guarantee that the bit pattern of NaNs are
conserved over arithmetic operations, the result of `is_sign_negative` on
a NaN might produce an unexpected or non-portable result. See the [specification
of NaN bit patterns](nan-bit-patterns.md#nan-bit-patterns) for more info. Use `self.signum() == -1.0`
if you need fully portable behavior (will return NaN for all NaNs).

For `f64`:

```rust
let f = 7.0_f64;
let g = -7.0_f64;

assert!(!f.is_sign_negative());
assert!(g.is_sign_negative());
```

Examples for [`f16`, `f32` and `f128`](is-sign-positive-and-is-sign-negative-examples.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L607), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L827), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L826), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L611).
