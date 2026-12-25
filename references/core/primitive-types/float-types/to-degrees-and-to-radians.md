# Float types: `to_degrees` and `to_radians`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `to_degrees`

For `f16` and `f128`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_degrees(self) -> Self
```

For `f32` and `f64`:

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_degrees(self) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32`:

`impl f32`. Stable since 1.7.0; const since 1.85.0.

For `f64`:

`impl f64`. Stable since 1.0.0; const since 1.85.0.

For all these types:

Converts radians to degrees.

### Unspecified precision

[Precision varies by platform, Rust version and call](../../../std/primitive-types/float-types/ln.md#unspecified-precision).

### Examples

For `f64`:

```rust
let angle = std::f64::consts::PI;

let abs_difference = (angle.to_degrees() - 180.0).abs();

assert!(abs_difference < 1e-10);
```

## `to_radians`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_radians(self) -> f64
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32`:

`impl f32`. Stable since 1.7.0; const since 1.85.0.

For `f64`:

`impl f64`. Stable since 1.0.0; const since 1.85.0.

For all these types:

Converts degrees to radians.

### Unspecified precision

[Precision varies by platform, Rust version and call](../../../std/primitive-types/float-types/ln.md#unspecified-precision).

### Examples

For `f64`:

```rust
let angle = 180.0_f64;

let abs_difference = (angle.to_radians() - std::f64::consts::PI).abs();

assert!(abs_difference < 1e-10);
```

Examples for [`f16`, `f32` and `f128`](to-degrees-and-to-radians-examples.md).

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L793), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L999), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L998), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L795).
