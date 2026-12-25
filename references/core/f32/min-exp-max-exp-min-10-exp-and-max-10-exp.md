# `std::f32`: deprecated exponent constants `MIN_EXP`, `MAX_EXP`, `MIN_10_EXP` and `MAX_10_EXP`

## `MIN_EXP`

```rust
pub const MIN_EXP: i32 = f32::MIN_EXP; // -125i32
```

`std::f32::MIN_EXP`, also `core::f32::MIN_EXP`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `MIN_EXP` associated constant on `f32`.

One greater than the minimum possible normal power of 2 exponent.
Use [`f32::MIN_EXP`](../primitive-types/float-types/constants/min-exp-and-max-exp.md#min_exp) instead.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let min = std::f32::MIN_EXP;

// intended way
let min = f32::MIN_EXP;
```

## `MAX_EXP`

```rust
pub const MAX_EXP: i32 = f32::MAX_EXP; // 128i32
```

`std::f32::MAX_EXP`, also `core::f32::MAX_EXP`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `MAX_EXP` associated constant on `f32`.

Maximum possible power of 2 exponent.
Use [`f32::MAX_EXP`](../primitive-types/float-types/constants/min-exp-and-max-exp.md#max_exp) instead.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let max = std::f32::MAX_EXP;

// intended way
let max = f32::MAX_EXP;
```

## `MIN_10_EXP`

```rust
pub const MIN_10_EXP: i32 = f32::MIN_10_EXP; // -37i32
```

`std::f32::MIN_10_EXP`, also `core::f32::MIN_10_EXP`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `MIN_10_EXP` associated constant on `f32`.

Minimum possible normal power of 10 exponent.
Use [`f32::MIN_10_EXP`](../primitive-types/float-types/constants/min-10-exp-and-max-10-exp.md#min_10_exp) instead.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let min = std::f32::MIN_10_EXP;

// intended way
let min = f32::MIN_10_EXP;
```

## `MAX_10_EXP`

```rust
pub const MAX_10_EXP: i32 = f32::MAX_10_EXP; // 38i32
```

`std::f32::MAX_10_EXP`, also `core::f32::MAX_10_EXP`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `MAX_10_EXP` associated constant on `f32`.

Maximum possible power of 10 exponent.
Use [`f32::MAX_10_EXP`](../primitive-types/float-types/constants/min-10-exp-and-max-10-exp.md#max_10_exp) instead.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let max = std::f32::MAX_10_EXP;

// intended way
let max = f32::MAX_10_EXP;
```

Source: [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f32.rs#L172).
