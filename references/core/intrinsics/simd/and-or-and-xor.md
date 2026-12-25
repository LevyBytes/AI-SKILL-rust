# SIMD intrinsics: `simd_and`, `simd_or` and `simd_xor`

## `simd_and`

```rust
pub const unsafe fn simd_and<T>(x: T, y: T) -> T
```

`std::intrinsics::simd::simd_and`, also `core::intrinsics::simd::simd_and`. Nightly-only: `core_intrinsics`.

"And"s vectors elementwise.

`T` must be a vector of integers.

## `simd_or`

```rust
pub const unsafe fn simd_or<T>(x: T, y: T) -> T
```

`std::intrinsics::simd::simd_or`, also `core::intrinsics::simd::simd_or`. Nightly-only: `core_intrinsics`.

"Ors" vectors elementwise.

`T` must be a vector of integers.

## `simd_xor`

```rust
pub const unsafe fn simd_xor<T>(x: T, y: T) -> T
```

`std::intrinsics::simd::simd_xor`, also `core::intrinsics::simd::simd_xor`. Nightly-only: `core_intrinsics`.

"Exclusive ors" vectors elementwise.

`T` must be a vector of integers.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L187).
