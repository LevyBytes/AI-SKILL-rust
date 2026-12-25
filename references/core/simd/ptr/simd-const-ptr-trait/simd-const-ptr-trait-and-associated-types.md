# `SimdConstPtr` trait with `Usize`, `Isize` and `Mask`

## `std::simd::ptr::SimdConstPtr` trait

```rust
pub trait SimdConstPtr: Copy
```

`std::simd::ptr::SimdConstPtr`, also `core::simd::ptr::SimdConstPtr`.

Nightly-only: `portable_simd`.

Operations on SIMD vectors of constant pointers.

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

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/ptr/const_ptr.rs#L4).
