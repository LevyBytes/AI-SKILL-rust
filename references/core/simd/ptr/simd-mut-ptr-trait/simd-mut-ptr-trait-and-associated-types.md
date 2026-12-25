# `SimdMutPtr` trait with `Usize`, `Isize` and `Mask`

## `std::simd::ptr::SimdMutPtr` trait

```rust
pub trait SimdMutPtr: Copy
```

`std::simd::ptr::SimdMutPtr`, also `core::simd::ptr::SimdMutPtr`.

Nightly-only: `portable_simd`.

Operations on SIMD vectors of mutable pointers.

## `Usize`

```rust
type Usize
```

Required. Nightly-only: `portable_simd`.

Vector of `usize` with the same number of elements.

## `Isize`

```rust
type Isize
```

Required. Nightly-only: `portable_simd`.

Vector of `isize` with the same number of elements.

## `Mask`

```rust
type Mask
```

Required. Nightly-only: `portable_simd`.

Mask type used for manipulating this SIMD vector type.

Source: [`mut_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/ptr/mut_ptr.rs#L4).
