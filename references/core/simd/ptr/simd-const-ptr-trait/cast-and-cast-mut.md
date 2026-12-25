# `SimdConstPtr`: `cast` and `cast_mut` with `CastPtr` and `MutPtr`

## `cast`

```rust
fn cast<T>(self) -> Self::CastPtr<T>
```

Required. Nightly-only: `portable_simd`.

Casts to a pointer of another type.

Equivalent to calling [`pointer::cast`](../../../primitive-types/pointer-type/casting/cast-and-try-cast-aligned.md) on each element.

## `CastPtr`

```rust
type CastPtr<T>
```

Required. Nightly-only: `portable_simd`.

Vector of const pointers with the same number of elements.

## `cast_mut`

```rust
fn cast_mut(self) -> Self::MutPtr
```

Required. Nightly-only: `portable_simd`.

Changes constness without changing the type.

Equivalent to calling [`pointer::cast_mut`](../../../primitive-types/pointer-type/casting/cast-mut-and-cast-const.md#cast_mut) on each element.

## `MutPtr`

```rust
type MutPtr
```

Required. Nightly-only: `portable_simd`.

Vector of mutable pointers to the same type.

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/ptr/const_ptr.rs#L26).
