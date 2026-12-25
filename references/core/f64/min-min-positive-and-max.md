# `std::f64`: deprecated range constants `MIN`, `MIN_POSITIVE` and `MAX`

## `MIN`

```rust
pub const MIN: f64 = f64::MIN; // -1.7976931348623157E+308f64
```

`std::f64::MIN`, also `core::f64::MIN`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `MIN` associated constant on `f64`.

Smallest finite `f64` value.
Use [`f64::MIN`](../primitive-types/float-types/constants/min-and-min-positive.md#min) instead.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let min = std::f64::MIN;

// intended way
let min = f64::MIN;
```

## `MIN_POSITIVE`

```rust
pub const MIN_POSITIVE: f64 = f64::MIN_POSITIVE; // 2.2250738585072014E-308f64
```

`std::f64::MIN_POSITIVE`, also `core::f64::MIN_POSITIVE`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `MIN_POSITIVE` associated constant on `f64`.

Smallest positive normal `f64` value.
Use [`f64::MIN_POSITIVE`](../primitive-types/float-types/constants/min-and-min-positive.md#min_positive) instead.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let min = std::f64::MIN_POSITIVE;

// intended way
let min = f64::MIN_POSITIVE;
```

## `MAX`

```rust
pub const MAX: f64 = f64::MAX; // 1.7976931348623157E+308f64
```

`std::f64::MAX`, also `core::f64::MAX`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `MAX` associated constant on `f64`.

Largest finite `f64` value.
Use [`f64::MAX`](../primitive-types/float-types/constants/max.md#max) instead.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let max = std::f64::MAX;

// intended way
let max = f64::MAX;
```

Source: [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L115).
