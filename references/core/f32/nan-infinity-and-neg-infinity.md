# `std::f32`: deprecated special values `NAN`, `INFINITY` and `NEG_INFINITY`

## `NAN`

```rust
pub const NAN: f32 = f32::NAN; // NaN_f32
```

`std::f32::NAN`, also `core::f32::NAN`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `NAN` associated constant on `f32`.

Not a Number (NaN).
Use [`f32::NAN`](../primitive-types/float-types/constants/nan-infinity-and-neg-infinity.md#nan) instead.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let nan = std::f32::NAN;

// intended way
let nan = f32::NAN;
```

## `INFINITY`

```rust
pub const INFINITY: f32 = f32::INFINITY; // +Inf_f32
```

`std::f32::INFINITY`, also `core::f32::INFINITY`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `INFINITY` associated constant on `f32`.

Infinity (∞).
Use [`f32::INFINITY`](../primitive-types/float-types/constants/nan-infinity-and-neg-infinity.md#infinity) instead.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let inf = std::f32::INFINITY;

// intended way
let inf = f32::INFINITY;
```

## `NEG_INFINITY`

```rust
pub const NEG_INFINITY: f32 = f32::NEG_INFINITY; // -Inf_f32
```

`std::f32::NEG_INFINITY`, also `core::f32::NEG_INFINITY`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `NEG_INFINITY` associated constant on `f32`.

Negative infinity (−∞).
Use [`f32::NEG_INFINITY`](../primitive-types/float-types/constants/nan-infinity-and-neg-infinity.md#neg_infinity) instead.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let ninf = std::f32::NEG_INFINITY;

// intended way
let ninf = f32::NEG_INFINITY;
```

Source: [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L244).
