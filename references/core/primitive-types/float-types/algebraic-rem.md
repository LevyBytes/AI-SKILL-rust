# Float types: `algebraic_rem`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `algebraic_rem`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub const fn algebraic_rem(self, rhs: f64) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`; const is nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.98.0; const since 1.98.0.

For all these types:

Float remainder that allows optimizations based on algebraic rules.

See [algebraic operators](algebraic-operators.md#algebraic-operators) for more info.

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L1678), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L1835), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L1813), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L1692).
