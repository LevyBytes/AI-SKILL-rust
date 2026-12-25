# `std::f64`: deprecated exponent constants `MIN_EXP`, `MAX_EXP`, `MIN_10_EXP` and `MAX_10_EXP`

## `MIN_EXP`

```rust
pub const MIN_EXP: i32 = f64::MIN_EXP; // -1_021i32
```

`std::f64::MIN_EXP`, also `core::f64::MIN_EXP`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `MIN_EXP` associated constant on `f64`.

One greater than the minimum possible normal power of 2 exponent.
Use [`f64::MIN_EXP`](../primitive-types/float-types/constants/min-exp-and-max-exp.md#min_exp) instead.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let min = std::f64::MIN_EXP;

// intended way
let min = f64::MIN_EXP;
```

## `MAX_EXP`

```rust
pub const MAX_EXP: i32 = f64::MAX_EXP; // 1_024i32
```

`std::f64::MAX_EXP`, also `core::f64::MAX_EXP`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `MAX_EXP` associated constant on `f64`.

Maximum possible power of 2 exponent.
Use [`f64::MAX_EXP`](../primitive-types/float-types/constants/min-exp-and-max-exp.md#max_exp) instead.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let max = std::f64::MAX_EXP;

// intended way
let max = f64::MAX_EXP;
```

## `MIN_10_EXP`

```rust
pub const MIN_10_EXP: i32 = f64::MIN_10_EXP; // -307i32
```

`std::f64::MIN_10_EXP`, also `core::f64::MIN_10_EXP`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `MIN_10_EXP` associated constant on `f64`.

Minimum possible normal power of 10 exponent.
Use [`f64::MIN_10_EXP`](../primitive-types/float-types/constants/min-10-exp-and-max-10-exp.md#min_10_exp) instead.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let min = std::f64::MIN_10_EXP;

// intended way
let min = f64::MIN_10_EXP;
```

## `MAX_10_EXP`

```rust
pub const MAX_10_EXP: i32 = f64::MAX_10_EXP; // 308i32
```

`std::f64::MAX_10_EXP`, also `core::f64::MAX_10_EXP`. Stable since 1.0.0. Deprecated since 1.99.0: replaced by the `MAX_10_EXP` associated constant on `f64`.

Maximum possible power of 10 exponent.
Use [`f64::MAX_10_EXP`](../primitive-types/float-types/constants/min-10-exp-and-max-10-exp.md#max_10_exp) instead.

### Examples

```rust
// deprecated way
# #[allow(deprecated)]
let max = std::f64::MAX_10_EXP;

// intended way
let max = f64::MAX_10_EXP;
```

Source: [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f64.rs#L172).
