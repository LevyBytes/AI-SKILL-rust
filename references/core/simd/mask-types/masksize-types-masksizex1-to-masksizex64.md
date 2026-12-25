# SIMD masks for pointer-sized elements: `masksizex1`, `masksizex2`, `masksizex4`, `masksizex8`, `masksizex16`, `masksizex32` and `masksizex64`

## `masksizex1` type alias

```rust
pub type masksizex1 = Mask<isize, $num_elements>;
```

`std::simd::masksizex1`, also `core::simd::masksizex1`. Nightly-only: `portable_simd`.

A SIMD mask with one element for vectors with pointer-sized element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[isize; 1]`.

## `masksizex2` type alias

```rust
pub type masksizex2 = Mask<isize, $num_elements>;
```

`std::simd::masksizex2`, also `core::simd::masksizex2`. Nightly-only: `portable_simd`.

A SIMD mask with two elements for vectors with pointer-sized element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[isize; 2]`.

## `masksizex4` type alias

```rust
pub type masksizex4 = Mask<isize, $num_elements>;
```

`std::simd::masksizex4`, also `core::simd::masksizex4`. Nightly-only: `portable_simd`.

A SIMD mask with four elements for vectors with pointer-sized element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[isize; 4]`.

## `masksizex8` type alias

```rust
pub type masksizex8 = Mask<isize, $num_elements>;
```

`std::simd::masksizex8`, also `core::simd::masksizex8`. Nightly-only: `portable_simd`.

A SIMD mask with eight elements for vectors with pointer-sized element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[isize; 8]`.

## `masksizex16` type alias

```rust
pub type masksizex16 = Mask<isize, $num_elements>;
```

`std::simd::masksizex16`, also `core::simd::masksizex16`. Nightly-only: `portable_simd`.

A SIMD mask with 16 elements for vectors with pointer-sized element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[isize; 16]`.

## `masksizex32` type alias

```rust
pub type masksizex32 = Mask<isize, $num_elements>;
```

`std::simd::masksizex32`, also `core::simd::masksizex32`. Nightly-only: `portable_simd`.

A SIMD mask with 32 elements for vectors with pointer-sized element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[isize; 32]`.

## `masksizex64` type alias

```rust
pub type masksizex64 = Mask<isize, $num_elements>;
```

`std::simd::masksizex64`, also `core::simd::masksizex64`. Nightly-only: `portable_simd`.

A SIMD mask with 64 elements for vectors with pointer-sized element types.

The layout of this type is unspecified, and may change between platforms and/or Rust versions, and code should not assume that it is equivalent to `[isize; 64]`.

Source: [`alias.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/alias.rs#L187).
