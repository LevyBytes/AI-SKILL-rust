# Traits implemented by `Simd`: `Shl` and `ShlAssign`

```rust
impl<T, U, const N: usize> ShlAssign<U> for Simd<T, N> where Self: Shl<U, Output = Self>, T: SimdElement
impl<T, const N: usize> Shl<&Simd<T, N>> for Simd<T, N> where T: SimdElement, Simd<T, N>: Shl<Simd<T, N>, Output = Simd<T, N>>
impl<T, const N: usize> Shl<Simd<T, N>> for &Simd<T, N> where T: SimdElement, Simd<T, N>: Shl<Simd<T, N>, Output = Simd<T, N>>
impl<'lhs, 'rhs, T, const N: usize> Shl<&'rhs Simd<T, N>> for &'lhs Simd<T, N> where T: SimdElement, Simd<T, N>: Shl<Simd<T, N>, Output = Simd<T, N>>
impl<const N: usize> Shl<i8> for Simd<i8, N>
impl<const N: usize> Shl<&i8> for Simd<i8, N>
impl<'lhs, const N: usize> Shl<i8> for &'lhs Simd<i8, N>
impl<'lhs, const N: usize> Shl<&i8> for &'lhs Simd<i8, N>
impl<const N: usize> Shl<i16> for Simd<i16, N>
impl<const N: usize> Shl<&i16> for Simd<i16, N>
impl<'lhs, const N: usize> Shl<i16> for &'lhs Simd<i16, N>
impl<'lhs, const N: usize> Shl<&i16> for &'lhs Simd<i16, N>
impl<const N: usize> Shl<i32> for Simd<i32, N>
impl<const N: usize> Shl<&i32> for Simd<i32, N>
impl<'lhs, const N: usize> Shl<i32> for &'lhs Simd<i32, N>
impl<'lhs, const N: usize> Shl<&i32> for &'lhs Simd<i32, N>
impl<const N: usize> Shl<i64> for Simd<i64, N>
impl<const N: usize> Shl<&i64> for Simd<i64, N>
impl<'lhs, const N: usize> Shl<i64> for &'lhs Simd<i64, N>
impl<'lhs, const N: usize> Shl<&i64> for &'lhs Simd<i64, N>
impl<const N: usize> Shl<isize> for Simd<isize, N>
impl<const N: usize> Shl<&isize> for Simd<isize, N>
impl<'lhs, const N: usize> Shl<isize> for &'lhs Simd<isize, N>
impl<'lhs, const N: usize> Shl<&isize> for &'lhs Simd<isize, N>
impl<const N: usize> Shl<u8> for Simd<u8, N>
impl<const N: usize> Shl<&u8> for Simd<u8, N>
impl<'lhs, const N: usize> Shl<u8> for &'lhs Simd<u8, N>
impl<'lhs, const N: usize> Shl<&u8> for &'lhs Simd<u8, N>
impl<const N: usize> Shl<u16> for Simd<u16, N>
impl<const N: usize> Shl<&u16> for Simd<u16, N>
impl<'lhs, const N: usize> Shl<u16> for &'lhs Simd<u16, N>
impl<'lhs, const N: usize> Shl<&u16> for &'lhs Simd<u16, N>
impl<const N: usize> Shl<u32> for Simd<u32, N>
impl<const N: usize> Shl<&u32> for Simd<u32, N>
impl<'lhs, const N: usize> Shl<u32> for &'lhs Simd<u32, N>
impl<'lhs, const N: usize> Shl<&u32> for &'lhs Simd<u32, N>
impl<const N: usize> Shl<u64> for Simd<u64, N>
impl<const N: usize> Shl<&u64> for Simd<u64, N>
impl<'lhs, const N: usize> Shl<u64> for &'lhs Simd<u64, N>
impl<'lhs, const N: usize> Shl<&u64> for &'lhs Simd<u64, N>
impl<const N: usize> Shl<usize> for Simd<usize, N>
impl<const N: usize> Shl<&usize> for Simd<usize, N>
impl<'lhs, const N: usize> Shl<usize> for &'lhs Simd<usize, N>
impl<'lhs, const N: usize> Shl<&usize> for &'lhs Simd<usize, N>
impl<const N: usize> Shl for Simd<i8, N> where i8: SimdElement
impl<const N: usize> Shl for Simd<i16, N> where i16: SimdElement
impl<const N: usize> Shl for Simd<i32, N> where i32: SimdElement
impl<const N: usize> Shl for Simd<i64, N> where i64: SimdElement
impl<const N: usize> Shl for Simd<isize, N> where isize: SimdElement
impl<const N: usize> Shl for Simd<u8, N> where u8: SimdElement
impl<const N: usize> Shl for Simd<u16, N> where u16: SimdElement
impl<const N: usize> Shl for Simd<u32, N> where u32: SimdElement
impl<const N: usize> Shl for Simd<u64, N> where u64: SimdElement
impl<const N: usize> Shl for Simd<usize, N> where usize: SimdElement
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L108).
