# SIMD masks for 64-bit elements: `mask64x1`, `mask64x2`, `mask64x4`, `mask64x8`, `mask64x16`, `mask64x32` and `mask64x64`

## `mask64x1` type alias

```rust
pub type mask64x1 = Mask<i64, $num_elements>;
```

`std::simd::mask64x1`, also `core::simd::mask64x1`. Nightly-only: `portable_simd`.

A SIMD mask with one element for vectors with 64-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i64; 1]`.

## `mask64x2` type alias

```rust
pub type mask64x2 = Mask<i64, $num_elements>;
```

`std::simd::mask64x2`, also `core::simd::mask64x2`. Nightly-only: `portable_simd`.

A SIMD mask with two elements for vectors with 64-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i64; 2]`.

## `mask64x4` type alias

```rust
pub type mask64x4 = Mask<i64, $num_elements>;
```

`std::simd::mask64x4`, also `core::simd::mask64x4`. Nightly-only: `portable_simd`.

A SIMD mask with four elements for vectors with 64-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i64; 4]`.

## `mask64x8` type alias

```rust
pub type mask64x8 = Mask<i64, $num_elements>;
```

`std::simd::mask64x8`, also `core::simd::mask64x8`. Nightly-only: `portable_simd`.

A SIMD mask with eight elements for vectors with 64-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i64; 8]`.

## `mask64x16` type alias

```rust
pub type mask64x16 = Mask<i64, $num_elements>;
```

`std::simd::mask64x16`, also `core::simd::mask64x16`. Nightly-only: `portable_simd`.

A SIMD mask with 16 elements for vectors with 64-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i64; 16]`.

## `mask64x32` type alias

```rust
pub type mask64x32 = Mask<i64, $num_elements>;
```

`std::simd::mask64x32`, also `core::simd::mask64x32`. Nightly-only: `portable_simd`.

A SIMD mask with 32 elements for vectors with 64-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i64; 32]`.

## `mask64x64` type alias

```rust
pub type mask64x64 = Mask<i64, $num_elements>;
```

`std::simd::mask64x64`, also `core::simd::mask64x64`. Nightly-only: `portable_simd`.

A SIMD mask with 64 elements for vectors with 64-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i64; 64]`.

Source: [`alias.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/alias.rs#L187).
