# Float types: `sin` and `cos`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `sin`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn sin(self) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.0.0.

For all these types:

Computes the sine of a number (in radians).

### Unspecified precision

For `f16` and `f128`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

For `f32` and `f64`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

### Examples

For `f64`:

```rust
let x = std::f64::consts::FRAC_PI_2;

let abs_difference = (x.sin() - 1.0).abs();

assert!(abs_difference < 1e-10);
```

## `cos`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub fn cos(self) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.0.0.

For all these types:

Computes the cosine of a number (in radians).

### Unspecified precision

For `f16` and `f128`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

For `f32` and `f64`:

[Precision varies by platform, Rust version and call](ln.md#unspecified-precision).

### Examples

For `f64`:

```rust
let x = 2.0 * std::f64::consts::PI;

let abs_difference = (x.cos() - 1.0).abs();

assert!(abs_difference < 1e-10);
```

Examples for [`f16`, `f32` and `f128`](sin-and-cos-examples.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f16.rs#L346), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L706), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L706), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f128.rs#L380).
