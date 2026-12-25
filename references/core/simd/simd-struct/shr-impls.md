# Traits implemented by `Simd`: `Shr` and `ShrAssign`

```rust
impl<T, U, const N: usize> ShrAssign<U> for Simd<T, N> where Self: Shr<U, Output = Self>, T: SimdElement
impl<T, const N: usize> Shr<&Simd<T, N>> for Simd<T, N> where T: SimdElement, Simd<T, N>: Shr<Simd<T, N>, Output = Simd<T, N>>
impl<T, const N: usize> Shr<Simd<T, N>> for &Simd<T, N> where T: SimdElement, Simd<T, N>: Shr<Simd<T, N>, Output = Simd<T, N>>
impl<'lhs, 'rhs, T, const N: usize> Shr<&'rhs Simd<T, N>> for &'lhs Simd<T, N> where T: SimdElement, Simd<T, N>: Shr<Simd<T, N>, Output = Simd<T, N>>
impl<const N: usize> Shr<i8> for Simd<i8, N>
impl<const N: usize> Shr<&i8> for Simd<i8, N>
impl<'lhs, const N: usize> Shr<i8> for &'lhs Simd<i8, N>
impl<'lhs, const N: usize> Shr<&i8> for &'lhs Simd<i8, N>
impl<const N: usize> Shr<i16> for Simd<i16, N>
impl<const N: usize> Shr<&i16> for Simd<i16, N>
impl<'lhs, const N: usize> Shr<i16> for &'lhs Simd<i16, N>
impl<'lhs, const N: usize> Shr<&i16> for &'lhs Simd<i16, N>
impl<const N: usize> Shr<i32> for Simd<i32, N>
impl<const N: usize> Shr<&i32> for Simd<i32, N>
impl<'lhs, const N: usize> Shr<i32> for &'lhs Simd<i32, N>
impl<'lhs, const N: usize> Shr<&i32> for &'lhs Simd<i32, N>
impl<const N: usize> Shr<i64> for Simd<i64, N>
impl<const N: usize> Shr<&i64> for Simd<i64, N>
impl<'lhs, const N: usize> Shr<i64> for &'lhs Simd<i64, N>
impl<'lhs, const N: usize> Shr<&i64> for &'lhs Simd<i64, N>
impl<const N: usize> Shr<isize> for Simd<isize, N>
impl<const N: usize> Shr<&isize> for Simd<isize, N>
impl<'lhs, const N: usize> Shr<isize> for &'lhs Simd<isize, N>
impl<'lhs, const N: usize> Shr<&isize> for &'lhs Simd<isize, N>
impl<const N: usize> Shr<u8> for Simd<u8, N>
impl<const N: usize> Shr<&u8> for Simd<u8, N>
impl<'lhs, const N: usize> Shr<u8> for &'lhs Simd<u8, N>
impl<'lhs, const N: usize> Shr<&u8> for &'lhs Simd<u8, N>
impl<const N: usize> Shr<u16> for Simd<u16, N>
impl<const N: usize> Shr<&u16> for Simd<u16, N>
impl<'lhs, const N: usize> Shr<u16> for &'lhs Simd<u16, N>
impl<'lhs, const N: usize> Shr<&u16> for &'lhs Simd<u16, N>
impl<const N: usize> Shr<u32> for Simd<u32, N>
impl<const N: usize> Shr<&u32> for Simd<u32, N>
impl<'lhs, const N: usize> Shr<u32> for &'lhs Simd<u32, N>
impl<'lhs, const N: usize> Shr<&u32> for &'lhs Simd<u32, N>
impl<const N: usize> Shr<u64> for Simd<u64, N>
impl<const N: usize> Shr<&u64> for Simd<u64, N>
impl<'lhs, const N: usize> Shr<u64> for &'lhs Simd<u64, N>
impl<'lhs, const N: usize> Shr<&u64> for &'lhs Simd<u64, N>
impl<const N: usize> Shr<usize> for Simd<usize, N>
impl<const N: usize> Shr<&usize> for Simd<usize, N>
impl<'lhs, const N: usize> Shr<usize> for &'lhs Simd<usize, N>
impl<'lhs, const N: usize> Shr<&usize> for &'lhs Simd<usize, N>
impl<const N: usize> Shr for Simd<i8, N> where i8: SimdElement
impl<const N: usize> Shr for Simd<i16, N> where i16: SimdElement
impl<const N: usize> Shr for Simd<i32, N> where i32: SimdElement
impl<const N: usize> Shr for Simd<i64, N> where i64: SimdElement
impl<const N: usize> Shr for Simd<isize, N> where isize: SimdElement
impl<const N: usize> Shr for Simd<u8, N> where u8: SimdElement
impl<const N: usize> Shr for Simd<u16, N> where u16: SimdElement
impl<const N: usize> Shr for Simd<u32, N> where u32: SimdElement
impl<const N: usize> Shr for Simd<u64, N> where u64: SimdElement
impl<const N: usize> Shr for Simd<usize, N> where usize: SimdElement
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L108).
