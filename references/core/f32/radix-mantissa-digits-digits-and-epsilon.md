# `std::f32`: deprecated precision constants `RADIX`, `MANTISSA_DIGITS`, `DIGITS` and `EPSILON`

## `RADIX`

```rust
pub const RADIX: u32 = f32::RADIX; // 2u32
```

`std::f32::RADIX`, also `core::f32::RADIX`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `RADIX` associated constant on `f32`.

The radix or base of the internal representation of `f32`.
Use [`f32::RADIX`](../primitive-types/float-types/constants/radix-and-bits-and-mantissa-digits.md#radix) instead.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let r = std::f32::RADIX;

// intended way
let r = f32::RADIX;
```

## `MANTISSA_DIGITS`

```rust
pub const MANTISSA_DIGITS: u32 = f32::MANTISSA_DIGITS; // 24u32
```

`std::f32::MANTISSA_DIGITS`, also `core::f32::MANTISSA_DIGITS`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `MANTISSA_DIGITS` associated constant on `f32`.

Number of significant digits in base 2.
Use [`f32::MANTISSA_DIGITS`](../primitive-types/float-types/constants/radix-and-bits-and-mantissa-digits.md#mantissa_digits) instead.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let d = std::f32::MANTISSA_DIGITS;

// intended way
let d = f32::MANTISSA_DIGITS;
```

## `DIGITS`

```rust
pub const DIGITS: u32 = f32::DIGITS; // 6u32
```

`std::f32::DIGITS`, also `core::f32::DIGITS`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `DIGITS` associated constant on `f32`.

Approximate number of significant digits in base 10.
Use [`f32::DIGITS`](../primitive-types/float-types/constants/digits-and-epsilon.md#digits) instead.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let d = std::f32::DIGITS;

// intended way
let d = f32::DIGITS;
```

## `EPSILON`

```rust
pub const EPSILON: f32 = f32::EPSILON; // 1.1920929E-7f32
```

`std::f32::EPSILON`, also `core::f32::EPSILON`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `EPSILON` associated constant on `f32`.

[Machine epsilon](https://en.wikipedia.org/wiki/Machine_epsilon) value for `f32`.
Use [`f32::EPSILON`](../primitive-types/float-types/constants/digits-and-epsilon.md#epsilon) instead.

This is the difference between `1.0` and the next larger representable number.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let e = std::f32::EPSILON;

// intended way
let e = f32::EPSILON;
```

Source: [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L36).
