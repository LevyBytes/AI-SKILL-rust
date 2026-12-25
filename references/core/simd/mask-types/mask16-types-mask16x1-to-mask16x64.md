# SIMD masks for 16-bit elements: `mask16x1`, `mask16x2`, `mask16x4`, `mask16x8`, `mask16x16`, `mask16x32` and `mask16x64`

## `mask16x1` type alias

```rust
pub type mask16x1 = Mask<i16, $num_elements>;
```

`std::simd::mask16x1`, also `core::simd::mask16x1`. Nightly-only: `portable_simd`.

A SIMD mask with one element for vectors with 16-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i16; 1]`.

## `mask16x2` type alias

```rust
pub type mask16x2 = Mask<i16, $num_elements>;
```

`std::simd::mask16x2`, also `core::simd::mask16x2`. Nightly-only: `portable_simd`.

A SIMD mask with two elements for vectors with 16-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i16; 2]`.

## `mask16x4` type alias

```rust
pub type mask16x4 = Mask<i16, $num_elements>;
```

`std::simd::mask16x4`, also `core::simd::mask16x4`. Nightly-only: `portable_simd`.

A SIMD mask with four elements for vectors with 16-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i16; 4]`.

## `mask16x8` type alias

```rust
pub type mask16x8 = Mask<i16, $num_elements>;
```

`std::simd::mask16x8`, also `core::simd::mask16x8`. Nightly-only: `portable_simd`.

A SIMD mask with eight elements for vectors with 16-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i16; 8]`.

## `mask16x16` type alias

```rust
pub type mask16x16 = Mask<i16, $num_elements>;
```

`std::simd::mask16x16`, also `core::simd::mask16x16`. Nightly-only: `portable_simd`.

A SIMD mask with 16 elements for vectors with 16-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i16; 16]`.

## `mask16x32` type alias

```rust
pub type mask16x32 = Mask<i16, $num_elements>;
```

`std::simd::mask16x32`, also `core::simd::mask16x32`. Nightly-only: `portable_simd`.

A SIMD mask with 32 elements for vectors with 16-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i16; 32]`.

## `mask16x64` type alias

```rust
pub type mask16x64 = Mask<i16, $num_elements>;
```

`std::simd::mask16x64`, also `core::simd::mask16x64`. Nightly-only: `portable_simd`.

A SIMD mask with 64 elements for vectors with 16-bit element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[i16; 64]`.

Source: [`alias.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/alias.rs#L187).
