# `SimdConstPtr`: `wrapping_offset`, `wrapping_add` and `wrapping_sub`

## `wrapping_offset`

```rust
fn wrapping_offset(self, offset: Self::Isize) -> Self
```

Required. Nightly-only: `portable_simd`.

Calculates the offset from a pointer using wrapping arithmetic.

Equivalent to calling [`pointer::wrapping_offset`](../../../primitive-types/pointer-type/arithmetic/wrapping-offset-and-wrapping-byte-offset-on-const.md#wrapping_offset) on each element.

## `wrapping_add`

```rust
fn wrapping_add(self, count: Self::Usize) -> Self
```

Required. Nightly-only: `portable_simd`.

Calculates the offset from a pointer using wrapping arithmetic.

Equivalent to calling [`pointer::wrapping_add`](../../../primitive-types/pointer-type/arithmetic/wrapping-add-and-wrapping-byte-add-on-const.md#wrapping_add) on each element.

## `wrapping_sub`

```rust
fn wrapping_sub(self, count: Self::Usize) -> Self
```

Required. Nightly-only: `portable_simd`.

Calculates the offset from a pointer using wrapping arithmetic.

Equivalent to calling [`pointer::wrapping_sub`](../../../primitive-types/pointer-type/arithmetic/wrapping-sub-and-wrapping-byte-sub-on-const.md#wrapping_sub) on each element.

Source: [`const_ptr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/ptr/const_ptr.rs#L54).
