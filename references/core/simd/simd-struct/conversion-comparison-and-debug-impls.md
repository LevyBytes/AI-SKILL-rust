# Traits implemented by `Simd`: conversions, comparison, `Default` and `Debug`

## Conversion traits

```rust
impl<T, const N: usize> AsRef<[T; N]> for Simd<T, N> where T: SimdElement
impl<T, const N: usize> AsMut<[T; N]> for Simd<T, N> where T: SimdElement
impl<T, const N: usize> AsRef<[T]> for Simd<T, N> where T: SimdElement
impl<T, const N: usize> AsMut<[T]> for Simd<T, N> where T: SimdElement
impl<T, const N: usize> From<[T; N]> for Simd<T, N> where T: SimdElement
impl<T, const N: usize> From<Simd<T, N>> for [T; N] where T: SimdElement
impl<T, const N: usize> TryFrom<&[T]> for Simd<T, N> where T: SimdElement
impl<T, const N: usize> TryFrom<&mut [T]> for Simd<T, N> where T: SimdElement
impl From<Simd<u8, 16>> for __m128i
impl From<Simd<u8, 32>> for __m256i
impl From<Simd<u8, 64>> for __m512i
impl From<Simd<i8, 16>> for __m128i
impl From<Simd<i8, 32>> for __m256i
impl From<Simd<i8, 64>> for __m512i
impl From<Simd<u16, 8>> for __m128i
impl From<Simd<u16, 16>> for __m256i
impl From<Simd<u16, 32>> for __m512i
impl From<Simd<i16, 8>> for __m128i
impl From<Simd<i16, 16>> for __m256i
impl From<Simd<i16, 32>> for __m512i
impl From<Simd<u32, 4>> for __m128i
impl From<Simd<u32, 8>> for __m256i
impl From<Simd<u32, 16>> for __m512i
impl From<Simd<i32, 4>> for __m128i
impl From<Simd<i32, 8>> for __m256i
impl From<Simd<i32, 16>> for __m512i
impl From<Simd<f32, 4>> for __m128
impl From<Simd<f32, 8>> for __m256
impl From<Simd<f32, 16>> for __m512
impl From<Simd<u64, 2>> for __m128i
impl From<Simd<u64, 4>> for __m256i
impl From<Simd<u64, 8>> for __m512i
impl From<Simd<i64, 2>> for __m128i
impl From<Simd<i64, 4>> for __m256i
impl From<Simd<i64, 8>> for __m512i
impl From<Simd<f64, 2>> for __m128d
impl From<Simd<f64, 4>> for __m256d
impl From<Simd<f64, 8>> for __m512d
```

## Comparison, cloning, hashing and marker traits

```rust
impl<T, const N: usize> Copy for Simd<T, N> where T: SimdElement
impl<T, const N: usize> Clone for Simd<T, N> where T: SimdElement
impl<T, const N: usize> Default for Simd<T, N> where T: SimdElement + Default
impl<T, const N: usize> PartialEq for Simd<T, N> where T: SimdElement + PartialEq
impl<T, const N: usize> PartialOrd for Simd<T, N> where T: SimdElement + PartialOrd
impl<T, const N: usize> Eq for Simd<T, N> where T: SimdElement + Eq
impl<T, const N: usize> Ord for Simd<T, N> where T: SimdElement + Ord
impl<T, const N: usize> Hash for Simd<T, N> where T: SimdElement + Hash
```

## Formatting and error traits

```rust
impl<T, const N: usize> Debug for Simd<T, N> where T: SimdElement + Debug
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L108).
