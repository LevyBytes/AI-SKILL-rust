# Float types: `DIGITS` and `EPSILON`

Written out for `f64`; `f16`, `f32` and `f128` read their own names there. A line that names types limits what follows to them.

## `DIGITS`

For `f16`:

```rust
pub const DIGITS: u32 = 3
```

For `f32`:

```rust
pub const DIGITS: u32 = 6
```

For `f64`:

```rust
pub const DIGITS: u32 = 15
```

For `f128`:

```rust
pub const DIGITS: u32 = 33
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.43.0.

For all these types:

Approximate number of significant digits in base 10.

This is the maximum x such that any decimal number with x
significant digits can be converted to `f64` and back without loss.

Equal to floor(log<sub>10</sub> 2<sup>[`MANTISSA_DIGITS`](radix-and-bits-and-mantissa-digits.md#mantissa_digits) &minus; 1</sup>).

## `EPSILON`

For `f16`:

```rust
pub const EPSILON: f16 = 9.7656e-4_f16
```

For `f32`:

```rust
pub const EPSILON: f32 = 1.1920929e-07_f32
```

For `f64`:

```rust
pub const EPSILON: f64 = 2.220446049250313e-16_f64
```

For `f128`:

```rust
pub const EPSILON: f128 = 1.92592994438723585305597794258492732e-34_f128
```

For `f16` and `f128`:

`impl f16`. Nightly-only: `f16`.

For `f32` and `f64`:

`impl f64`. Stable since 1.43.0.

For all these types:

[Machine epsilon](https://en.wikipedia.org/wiki/Machine_epsilon) value for `f64`.

This is the difference between `1.0` and the next larger representable number.

Equal to 2<sup>1 &minus; [`MANTISSA_DIGITS`](radix-and-bits-and-mantissa-digits.md#mantissa_digits)</sup>.

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L154), [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L408), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L408), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L160).
