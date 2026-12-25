# Float types: `recip`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

For `f16` and `f128`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn recip(self) -> Self
```

For `f32` and `f64`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn recip(self) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.0.0; const since 1.85.0.

For all these types:

Takes the reciprocal (inverse) of a number, `1/x`.

For `f64`:

```rust
let x = 2.0_f64;
let abs_difference = (x.recip() - (1.0 / x)).abs();

assert!(abs_difference < 1e-10);
```

Examples for [`f16`, `f32` and `f128`](recip-examples.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L767), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L974), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L973), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L769).
