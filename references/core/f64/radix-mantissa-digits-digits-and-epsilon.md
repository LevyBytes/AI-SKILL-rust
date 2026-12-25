# `std::f64`: deprecated precision constants `RADIX`, `MANTISSA_DIGITS`, `DIGITS` and `EPSILON`

## `RADIX`

```rust
pub const RADIX: u32 = f64::RADIX; // 2u32
```

`std::f64::RADIX`, also `core::f64::RADIX`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `RADIX` associated constant on `f64`.

The radix or base of the internal representation of `f64`.
Use [`f64::RADIX`](../primitive-types/float-types/constants/radix-and-bits-and-mantissa-digits.md#radix) instead.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let r = std::f64::RADIX;

// intended way
let r = f64::RADIX;
```

## `MANTISSA_DIGITS`

```rust
pub const MANTISSA_DIGITS: u32 = f64::MANTISSA_DIGITS; // 53u32
```

`std::f64::MANTISSA_DIGITS`, also `core::f64::MANTISSA_DIGITS`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `MANTISSA_DIGITS` associated constant on `f64`.

Number of significant digits in base 2.
Use [`f64::MANTISSA_DIGITS`](../primitive-types/float-types/constants/radix-and-bits-and-mantissa-digits.md#mantissa_digits) instead.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let d = std::f64::MANTISSA_DIGITS;

// intended way
let d = f64::MANTISSA_DIGITS;
```

## `DIGITS`

```rust
pub const DIGITS: u32 = f64::DIGITS; // 15u32
```

`std::f64::DIGITS`, also `core::f64::DIGITS`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `DIGITS` associated constant on `f64`.

Approximate number of significant digits in base 10.
Use [`f64::DIGITS`](../primitive-types/float-types/constants/digits-and-epsilon.md#digits) instead.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let d = std::f64::DIGITS;

// intended way
let d = f64::DIGITS;
```

## `EPSILON`

```rust
pub const EPSILON: f64 = f64::EPSILON; // 2.2204460492503131E-16f64
```

`std::f64::EPSILON`, also `core::f64::EPSILON`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `EPSILON` associated constant on `f64`.

[Machine epsilon](https://en.wikipedia.org/wiki/Machine_epsilon) value for `f64`.
Use [`f64::EPSILON`](../primitive-types/float-types/constants/digits-and-epsilon.md#epsilon) instead.

This is the difference between `1.0` and the next larger representable number.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let e = std::f64::EPSILON;

// intended way
let e = f64::EPSILON;
```

Source: [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L36).
