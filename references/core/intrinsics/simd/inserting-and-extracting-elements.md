# SIMD intrinsics: `simd_insert`, `simd_extract`, `simd_insert_dyn` and `simd_extract_dyn`

## `simd_insert`

```rust
pub const unsafe fn simd_insert<T, U>(x: T, idx: u32, val: U) -> T
```

`std::intrinsics::simd::simd_insert`, also `core::intrinsics::simd::simd_insert`. Nightly-only: `core_intrinsics`.

Inserts an element into a vector, returning the updated vector.

`T` must be a vector with element type `U`, and `idx` must be `const`.

### Safety

`idx` must be in-bounds of the vector.

## `simd_extract`

```rust
pub const unsafe fn simd_extract<T, U>(x: T, idx: u32) -> U
```

`std::intrinsics::simd::simd_extract`, also `core::intrinsics::simd::simd_extract`. Nightly-only: `core_intrinsics`.

Extracts an element from a vector.

`T` must be a vector with element type `U`, and `idx` must be `const`.

### Safety

`idx` must be const and in-bounds of the vector.

## `simd_insert_dyn`

```rust
pub const unsafe fn simd_insert_dyn<T, U>(x: T, idx: u32, val: U) -> T
```

`std::intrinsics::simd::simd_insert_dyn`, also `core::intrinsics::simd::simd_insert_dyn`. Nightly-only: `core_intrinsics`.

Inserts an element into a vector, returning the updated vector.

`T` must be a vector with element type `U`.

If the index is `const`, [`simd_insert`](#simd_insert) may emit better assembly.

### Safety

`idx` must be in-bounds of the vector.

## `simd_extract_dyn`

```rust
pub const unsafe fn simd_extract_dyn<T, U>(x: T, idx: u32) -> U
```

`std::intrinsics::simd::simd_extract_dyn`, also `core::intrinsics::simd::simd_extract_dyn`. Nightly-only: `core_intrinsics`.

Extracts an element from a vector.

`T` must be a vector with element type `U`.

If the index is `const`, [`simd_extract`](#simd_extract) may emit better assembly.

### Safety

`idx` must be in-bounds of the vector.

Source: [`simd`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/intrinsics/simd/mod.rs#L18).
