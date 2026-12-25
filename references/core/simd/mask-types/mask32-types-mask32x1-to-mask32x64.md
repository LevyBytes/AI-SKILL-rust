# SIMD masks for 32-bit elements: `mask32x1`, `mask32x2`, `mask32x4`, `mask32x8`, `mask32x16`, `mask32x32` and `mask32x64`

## `mask32x1` type alias

```rust
pub type mask32x1 = Mask<i32, $num_elements>;
```

`std::simd::mask32x1`, also `core::simd::mask32x1`. Nightly-only: `portable_simd`.

A SIMD mask with one element for vectors with 32-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i32; 1]`.

## `mask32x2` type alias

```rust
pub type mask32x2 = Mask<i32, $num_elements>;
```

`std::simd::mask32x2`, also `core::simd::mask32x2`. Nightly-only: `portable_simd`.

A SIMD mask with two elements for vectors with 32-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i32; 2]`.

## `mask32x4` type alias

```rust
pub type mask32x4 = Mask<i32, $num_elements>;
```

`std::simd::mask32x4`, also `core::simd::mask32x4`. Nightly-only: `portable_simd`.

A SIMD mask with four elements for vectors with 32-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i32; 4]`.

## `mask32x8` type alias

```rust
pub type mask32x8 = Mask<i32, $num_elements>;
```

`std::simd::mask32x8`, also `core::simd::mask32x8`. Nightly-only: `portable_simd`.

A SIMD mask with eight elements for vectors with 32-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i32; 8]`.

## `mask32x16` type alias

```rust
pub type mask32x16 = Mask<i32, $num_elements>;
```

`std::simd::mask32x16`, also `core::simd::mask32x16`. Nightly-only: `portable_simd`.

A SIMD mask with 16 elements for vectors with 32-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i32; 16]`.

## `mask32x32` type alias

```rust
pub type mask32x32 = Mask<i32, $num_elements>;
```

`std::simd::mask32x32`, also `core::simd::mask32x32`. Nightly-only: `portable_simd`.

A SIMD mask with 32 elements for vectors with 32-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i32; 32]`.

## `mask32x64` type alias

```rust
pub type mask32x64 = Mask<i32, $num_elements>;
```

`std::simd::mask32x64`, also `core::simd::mask32x64`. Nightly-only: `portable_simd`.

A SIMD mask with 64 elements for vectors with 32-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i32; 64]`.

Source: [`alias.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/alias.rs#L187).
