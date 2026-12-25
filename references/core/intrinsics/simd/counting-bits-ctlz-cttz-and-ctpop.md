# SIMD bit counts: `simd_ctlz`, `simd_cttz` and `simd_ctpop`

## `simd_ctlz`

```rust
pub const unsafe fn simd_ctlz<T>(x: T) -> T
```

`std::intrinsics::simd::simd_ctlz`, also `core::intrinsics::simd::simd_ctlz`. Nightly-only: `core_intrinsics`.

Counts the leading zeros of each element.

`T` must be a vector of integers.

## `simd_cttz`

```rust
pub const unsafe fn simd_cttz<T>(x: T) -> T
```

`std::intrinsics::simd::simd_cttz`, also `core::intrinsics::simd::simd_cttz`. Nightly-only: `core_intrinsics`.

Counts the trailing zeros of each element.

`T` must be a vector of integers.

## `simd_ctpop`

```rust
pub const unsafe fn simd_ctpop<T>(x: T) -> T
```

`std::intrinsics::simd::simd_ctpop`, also `core::intrinsics::simd::simd_ctpop`. Nightly-only: `core_intrinsics`.

Counts the number of ones in each element.

`T` must be a vector of integers.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L717).
