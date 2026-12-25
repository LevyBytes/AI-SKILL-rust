# Float types: exponentials with `exp` and `exp2`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `exp`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn exp(self) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.0.0.

For all these types:

Returns `e^(self)`, (the exponential function).

### Unspecified precision

For `f16` and `f128`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

For `f32` and `f64`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

### Examples

For `f64`:

```rust
let one = 1.0_f64;
// e^1
let e = one.exp();

// ln(e) - 1 == 0
let abs_difference = (e.ln() - 1.0).abs();

assert!(abs_difference < 1e-10);
```

## `exp2`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn exp2(self) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.0.0.

For all these types:

Returns `2^(self)`.

### Unspecified precision

For `f16` and `f128`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

For `f32` and `f64`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

### Examples

For `f64`:

```rust
let f = 2.0_f64;

// 2^2 - 4 == 0
let abs_difference = (f.exp2() - 4.0).abs();

assert!(abs_difference < 1e-10);
```

Examples for other types: [`f16`, `f32` and `f128`](exp-and-exp2-examples-f16-to-f128.md), [`f128`](exp-and-exp2-examples-f128.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f16.rs#L83), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L418), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L418), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L83).
