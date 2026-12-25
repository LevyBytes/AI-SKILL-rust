# Traits implemented by `Simd`: `BitAnd`, `BitOr`, `BitXor`, `Not` and their assignment forms

```rust
impl<T, U, const N: usize> BitAndAssign<U> for Simd<T, N> where Self: BitAnd<U, Output = Self>, T: SimdElement
impl<T, const N: usize> BitAnd<&Simd<T, N>> for Simd<T, N> where T: SimdElement, Simd<T, N>: BitAnd<Simd<T, N>, Output = Simd<T, N>>
impl<T, const N: usize> BitAnd<Simd<T, N>> for &Simd<T, N> where T: SimdElement, Simd<T, N>: BitAnd<Simd<T, N>, Output = Simd<T, N>>
impl<'lhs, 'rhs, T, const N: usize> BitAnd<&'rhs Simd<T, N>> for &'lhs Simd<T, N> where T: SimdElement, Simd<T, N>: BitAnd<Simd<T, N>, Output = Simd<T, N>>
impl<const N: usize> BitAnd for Simd<i8, N> where i8: SimdElement
impl<const N: usize> BitAnd for Simd<i16, N> where i16: SimdElement
impl<const N: usize> BitAnd for Simd<i32, N> where i32: SimdElement
impl<const N: usize> BitAnd for Simd<i64, N> where i64: SimdElement
impl<const N: usize> BitAnd for Simd<isize, N> where isize: SimdElement
impl<const N: usize> BitAnd for Simd<u8, N> where u8: SimdElement
impl<const N: usize> BitAnd for Simd<u16, N> where u16: SimdElement
impl<const N: usize> BitAnd for Simd<u32, N> where u32: SimdElement
impl<const N: usize> BitAnd for Simd<u64, N> where u64: SimdElement
impl<const N: usize> BitAnd for Simd<usize, N> where usize: SimdElement
impl<T, U, const N: usize> BitOrAssign<U> for Simd<T, N> where Self: BitOr<U, Output = Self>, T: SimdElement
impl<T, const N: usize> BitOr<&Simd<T, N>> for Simd<T, N> where T: SimdElement, Simd<T, N>: BitOr<Simd<T, N>, Output = Simd<T, N>>
impl<T, const N: usize> BitOr<Simd<T, N>> for &Simd<T, N> where T: SimdElement, Simd<T, N>: BitOr<Simd<T, N>, Output = Simd<T, N>>
impl<'lhs, 'rhs, T, const N: usize> BitOr<&'rhs Simd<T, N>> for &'lhs Simd<T, N> where T: SimdElement, Simd<T, N>: BitOr<Simd<T, N>, Output = Simd<T, N>>
impl<const N: usize> BitOr for Simd<i8, N> where i8: SimdElement
impl<const N: usize> BitOr for Simd<i16, N> where i16: SimdElement
impl<const N: usize> BitOr for Simd<i32, N> where i32: SimdElement
impl<const N: usize> BitOr for Simd<i64, N> where i64: SimdElement
impl<const N: usize> BitOr for Simd<isize, N> where isize: SimdElement
impl<const N: usize> BitOr for Simd<u8, N> where u8: SimdElement
impl<const N: usize> BitOr for Simd<u16, N> where u16: SimdElement
impl<const N: usize> BitOr for Simd<u32, N> where u32: SimdElement
impl<const N: usize> BitOr for Simd<u64, N> where u64: SimdElement
impl<const N: usize> BitOr for Simd<usize, N> where usize: SimdElement
impl<T, U, const N: usize> BitXorAssign<U> for Simd<T, N> where Self: BitXor<U, Output = Self>, T: SimdElement
impl<T, const N: usize> BitXor<&Simd<T, N>> for Simd<T, N> where T: SimdElement, Simd<T, N>: BitXor<Simd<T, N>, Output = Simd<T, N>>
impl<T, const N: usize> BitXor<Simd<T, N>> for &Simd<T, N> where T: SimdElement, Simd<T, N>: BitXor<Simd<T, N>, Output = Simd<T, N>>
impl<'lhs, 'rhs, T, const N: usize> BitXor<&'rhs Simd<T, N>> for &'lhs Simd<T, N> where T: SimdElement, Simd<T, N>: BitXor<Simd<T, N>, Output = Simd<T, N>>
impl<const N: usize> BitXor for Simd<i8, N> where i8: SimdElement
impl<const N: usize> BitXor for Simd<i16, N> where i16: SimdElement
impl<const N: usize> BitXor for Simd<i32, N> where i32: SimdElement
impl<const N: usize> BitXor for Simd<i64, N> where i64: SimdElement
impl<const N: usize> BitXor for Simd<isize, N> where isize: SimdElement
impl<const N: usize> BitXor for Simd<u8, N> where u8: SimdElement
impl<const N: usize> BitXor for Simd<u16, N> where u16: SimdElement
impl<const N: usize> BitXor for Simd<u32, N> where u32: SimdElement
impl<const N: usize> BitXor for Simd<u64, N> where u64: SimdElement
impl<const N: usize> BitXor for Simd<usize, N> where usize: SimdElement
impl<const N: usize> Not for Simd<i8, N> where i8: SimdElement
impl<const N: usize> Not for Simd<i16, N> where i16: SimdElement
impl<const N: usize> Not for Simd<i32, N> where i32: SimdElement
impl<const N: usize> Not for Simd<i64, N> where i64: SimdElement
impl<const N: usize> Not for Simd<isize, N> where isize: SimdElement
impl<const N: usize> Not for Simd<u8, N> where u8: SimdElement
impl<const N: usize> Not for Simd<u16, N> where u16: SimdElement
impl<const N: usize> Not for Simd<u32, N> where u32: SimdElement
impl<const N: usize> Not for Simd<u64, N> where u64: SimdElement
impl<const N: usize> Not for Simd<usize, N> where usize: SimdElement
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L108).
