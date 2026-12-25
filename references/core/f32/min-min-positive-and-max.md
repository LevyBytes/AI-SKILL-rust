# `std::f32`: deprecated range constants `MIN`, `MIN_POSITIVE` and `MAX`

## `MIN`

```rust
pub const MIN: f32 = f32::MIN; // -3.40282347E+38f32
```

`std::f32::MIN`, also `core::f32::MIN`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `MIN` associated constant on `f32`.

Smallest finite `f32` value.
Use [`f32::MIN`](../primitive-types/float-types/constants/min-and-min-positive.md#min) instead.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let min = std::f32::MIN;

// intended way
let min = f32::MIN;
```

## `MIN_POSITIVE`

```rust
pub const MIN_POSITIVE: f32 = f32::MIN_POSITIVE; // 1.17549435E-38f32
```

`std::f32::MIN_POSITIVE`, also `core::f32::MIN_POSITIVE`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `MIN_POSITIVE` associated constant on `f32`.

Smallest positive normal `f32` value.
Use [`f32::MIN_POSITIVE`](../primitive-types/float-types/constants/min-and-min-positive.md#min_positive) instead.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let min = std::f32::MIN_POSITIVE;

// intended way
let min = f32::MIN_POSITIVE;
```

## `MAX`

```rust
pub const MAX: f32 = f32::MAX; // 3.40282347E+38f32
```

`std::f32::MAX`, also `core::f32::MAX`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `MAX` associated constant on `f32`.

Largest finite `f32` value.
Use [`f32::MAX`](../primitive-types/float-types/constants/max.md#max) instead.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let max = std::f32::MAX;

// intended way
let max = f32::MAX;
```

Source: [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L115).
