# `std::f64`: deprecated special values `NAN`, `INFINITY` and `NEG_INFINITY`

## `NAN`

```rust
pub const NAN: f64 = f64::NAN; // NaN_f64
```

`std::f64::NAN`, also `core::f64::NAN`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `NAN` associated constant on `f64`.

Not a Number (NaN).
Use [`f64::NAN`](../primitive-types/float-types/constants/nan-infinity-and-neg-infinity.md#nan) instead.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let nan = std::f64::NAN;

// intended way
let nan = f64::NAN;
```

## `INFINITY`

```rust
pub const INFINITY: f64 = f64::INFINITY; // +Inf_f64
```

`std::f64::INFINITY`, also `core::f64::INFINITY`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `INFINITY` associated constant on `f64`.

Infinity (∞).
Use [`f64::INFINITY`](../primitive-types/float-types/constants/nan-infinity-and-neg-infinity.md#infinity) instead.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let inf = std::f64::INFINITY;

// intended way
let inf = f64::INFINITY;
```

## `NEG_INFINITY`

```rust
pub const NEG_INFINITY: f64 = f64::NEG_INFINITY; // -Inf_f64
```

`std::f64::NEG_INFINITY`, also `core::f64::NEG_INFINITY`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `NEG_INFINITY` associated constant on `f64`.

Negative infinity (−∞).
Use [`f64::NEG_INFINITY`](../primitive-types/float-types/constants/nan-infinity-and-neg-infinity.md#neg_infinity) instead.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let ninf = std::f64::NEG_INFINITY;

// intended way
let ninf = f64::NEG_INFINITY;
```

Source: [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L244).
