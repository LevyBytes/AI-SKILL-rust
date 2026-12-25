# SIMD masks for 8-bit elements: `mask8x1`, `mask8x2`, `mask8x4`, `mask8x8`, `mask8x16`, `mask8x32` and `mask8x64`

## `mask8x1` type alias

```rust
pub type mask8x1 = Mask<i8, $num_elements>;
```

`std::simd::mask8x1`, also `core::simd::mask8x1`. Nightly-only: `portable_simd`.

A SIMD mask with one element for vectors with 8-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i8; 1]`.

## `mask8x2` type alias

```rust
pub type mask8x2 = Mask<i8, $num_elements>;
```

`std::simd::mask8x2`, also `core::simd::mask8x2`. Nightly-only: `portable_simd`.

A SIMD mask with two elements for vectors with 8-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i8; 2]`.

## `mask8x4` type alias

```rust
pub type mask8x4 = Mask<i8, $num_elements>;
```

`std::simd::mask8x4`, also `core::simd::mask8x4`. Nightly-only: `portable_simd`.

A SIMD mask with four elements for vectors with 8-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i8; 4]`.

## `mask8x8` type alias

```rust
pub type mask8x8 = Mask<i8, $num_elements>;
```

`std::simd::mask8x8`, also `core::simd::mask8x8`. Nightly-only: `portable_simd`.

A SIMD mask with eight elements for vectors with 8-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i8; 8]`.

## `mask8x16` type alias

```rust
pub type mask8x16 = Mask<i8, $num_elements>;
```

`std::simd::mask8x16`, also `core::simd::mask8x16`. Nightly-only: `portable_simd`.

A SIMD mask with 16 elements for vectors with 8-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i8; 16]`.

## `mask8x32` type alias

```rust
pub type mask8x32 = Mask<i8, $num_elements>;
```

`std::simd::mask8x32`, also `core::simd::mask8x32`. Nightly-only: `portable_simd`.

A SIMD mask with 32 elements for vectors with 8-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i8; 32]`.

## `mask8x64` type alias

```rust
pub type mask8x64 = Mask<i8, $num_elements>;
```

`std::simd::mask8x64`, also `core::simd::mask8x64`. Nightly-only: `portable_simd`.

A SIMD mask with 64 elements for vectors with 8-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i8; 64]`.

Source: [`alias.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/alias.rs#L187).
