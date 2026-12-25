# Traits implemented by `Simd`: `Div`, `Rem` and their assignment forms

## Traits implemented by `Simd`: `DivAssign` and `Div`

```rust
impl<T, U, const N: usize> DivAssign<U> for Simd<T, N> where Self: Div<U, Output = Self>, T: SimdElement
impl<T, const N: usize> Div<&Simd<T, N>> for Simd<T, N> where T: SimdElement, Simd<T, N>: Div<Simd<T, N>, Output = Simd<T, N>>
impl<T, const N: usize> Div<Simd<T, N>> for &Simd<T, N> where T: SimdElement, Simd<T, N>: Div<Simd<T, N>, Output = Simd<T, N>>
impl<'lhs, 'rhs, T, const N: usize> Div<&'rhs Simd<T, N>> for &'lhs Simd<T, N> where T: SimdElement, Simd<T, N>: Div<Simd<T, N>, Output = Simd<T, N>>
impl<const N: usize> Div for Simd<i8, N> where i8: SimdElement
impl<const N: usize> Div for Simd<i16, N> where i16: SimdElement
impl<const N: usize> Div for Simd<i32, N> where i32: SimdElement
impl<const N: usize> Div for Simd<i64, N> where i64: SimdElement
impl<const N: usize> Div for Simd<isize, N> where isize: SimdElement
impl<const N: usize> Div for Simd<u8, N> where u8: SimdElement
impl<const N: usize> Div for Simd<u16, N> where u16: SimdElement
impl<const N: usize> Div for Simd<u32, N> where u32: SimdElement
impl<const N: usize> Div for Simd<u64, N> where u64: SimdElement
impl<const N: usize> Div for Simd<usize, N> where usize: SimdElement
impl<const N: usize> Div for Simd<f16, N> where f16: SimdElement
impl<const N: usize> Div for Simd<f32, N> where f32: SimdElement
impl<const N: usize> Div for Simd<f64, N> where f64: SimdElement
```

## Traits implemented by `Simd`: `RemAssign` and `Rem`

```rust
impl<T, U, const N: usize> RemAssign<U> for Simd<T, N> where Self: Rem<U, Output = Self>, T: SimdElement
impl<T, const N: usize> Rem<&Simd<T, N>> for Simd<T, N> where T: SimdElement, Simd<T, N>: Rem<Simd<T, N>, Output = Simd<T, N>>
impl<T, const N: usize> Rem<Simd<T, N>> for &Simd<T, N> where T: SimdElement, Simd<T, N>: Rem<Simd<T, N>, Output = Simd<T, N>>
impl<'lhs, 'rhs, T, const N: usize> Rem<&'rhs Simd<T, N>> for &'lhs Simd<T, N> where T: SimdElement, Simd<T, N>: Rem<Simd<T, N>, Output = Simd<T, N>>
impl<const N: usize> Rem for Simd<i8, N> where i8: SimdElement
impl<const N: usize> Rem for Simd<i16, N> where i16: SimdElement
impl<const N: usize> Rem for Simd<i32, N> where i32: SimdElement
impl<const N: usize> Rem for Simd<i64, N> where i64: SimdElement
impl<const N: usize> Rem for Simd<isize, N> where isize: SimdElement
impl<const N: usize> Rem for Simd<u8, N> where u8: SimdElement
impl<const N: usize> Rem for Simd<u16, N> where u16: SimdElement
impl<const N: usize> Rem for Simd<u32, N> where u32: SimdElement
impl<const N: usize> Rem for Simd<u64, N> where u64: SimdElement
impl<const N: usize> Rem for Simd<usize, N> where usize: SimdElement
impl<const N: usize> Rem for Simd<f16, N> where f16: SimdElement
impl<const N: usize> Rem for Simd<f32, N> where f32: SimdElement
impl<const N: usize> Rem for Simd<f64, N> where f64: SimdElement
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L108).
