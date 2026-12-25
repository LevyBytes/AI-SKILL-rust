# Float types: special values `NAN`, `INFINITY` and `NEG_INFINITY`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `NAN`

```rust
pub const NAN: f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.43.0.

For all these types:

Not a Number (NaN).

Note that IEEE 754 doesn't define just a single NaN value; a plethora of bit patterns are
considered to be NaN. Furthermore, the standard makes a difference between a "signaling" and
a "quiet" NaN, and allows inspecting its "payload" (the unspecified bits in the bit pattern)
and its sign. See the [specification of NaN bit patterns](../nan-bit-patterns.md#nan-bit-patterns) for more
info.

This constant is guaranteed to be a quiet NaN (on targets that follow the Rust assumptions
that the quiet/signaling bit being set to 1 indicates a quiet NaN). Beyond that, nothing is
guaranteed about the specific bit pattern chosen here: both payload and sign are arbitrary.
The concrete bit pattern may change across Rust versions and target platforms.

## `INFINITY`

```rust
pub const INFINITY: f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.43.0.

For all these types:

Infinity (∞).

## `NEG_INFINITY`

```rust
pub const NEG_INFINITY: f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.43.0.

For all these types:

Negative infinity (−∞).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L264), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L517), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L516), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L270).
