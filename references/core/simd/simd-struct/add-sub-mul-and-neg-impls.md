# Traits implemented by `Simd`: `Add`, `Sub`, `Mul`, `Neg` and their assignment forms

## Traits implemented by `Simd`: `AddAssign` and `Add`

```rust
impl<T, U, const N: usize> AddAssign<U> for Simd<T, N> where Self: Add<U, Output = Self>, T: SimdElement
impl<T, const N: usize> Add<&Simd<T, N>> for Simd<T, N> where T: SimdElement, Simd<T, N>: Add<Simd<T, N>, Output = Simd<T, N>>
impl<T, const N: usize> Add<Simd<T, N>> for &Simd<T, N> where T: SimdElement, Simd<T, N>: Add<Simd<T, N>, Output = Simd<T, N>>
impl<'lhs, 'rhs, T, const N: usize> Add<&'rhs Simd<T, N>> for &'lhs Simd<T, N> where T: SimdElement, Simd<T, N>: Add<Simd<T, N>, Output = Simd<T, N>>
impl<const N: usize> Add for Simd<i8, N> where i8: SimdElement
impl<const N: usize> Add for Simd<i16, N> where i16: SimdElement
impl<const N: usize> Add for Simd<i32, N> where i32: SimdElement
impl<const N: usize> Add for Simd<i64, N> where i64: SimdElement
impl<const N: usize> Add for Simd<isize, N> where isize: SimdElement
impl<const N: usize> Add for Simd<u8, N> where u8: SimdElement
impl<const N: usize> Add for Simd<u16, N> where u16: SimdElement
impl<const N: usize> Add for Simd<u32, N> where u32: SimdElement
impl<const N: usize> Add for Simd<u64, N> where u64: SimdElement
impl<const N: usize> Add for Simd<usize, N> where usize: SimdElement
impl<const N: usize> Add for Simd<f16, N> where f16: SimdElement
impl<const N: usize> Add for Simd<f32, N> where f32: SimdElement
impl<const N: usize> Add for Simd<f64, N> where f64: SimdElement
```

## Traits implemented by `Simd`: `SubAssign` and `Sub`

```rust
impl<T, U, const N: usize> SubAssign<U> for Simd<T, N> where Self: Sub<U, Output = Self>, T: SimdElement
impl<T, const N: usize> Sub<&Simd<T, N>> for Simd<T, N> where T: SimdElement, Simd<T, N>: Sub<Simd<T, N>, Output = Simd<T, N>>
impl<T, const N: usize> Sub<Simd<T, N>> for &Simd<T, N> where T: SimdElement, Simd<T, N>: Sub<Simd<T, N>, Output = Simd<T, N>>
impl<'lhs, 'rhs, T, const N: usize> Sub<&'rhs Simd<T, N>> for &'lhs Simd<T, N> where T: SimdElement, Simd<T, N>: Sub<Simd<T, N>, Output = Simd<T, N>>
impl<const N: usize> Sub for Simd<i8, N> where i8: SimdElement
impl<const N: usize> Sub for Simd<i16, N> where i16: SimdElement
impl<const N: usize> Sub for Simd<i32, N> where i32: SimdElement
impl<const N: usize> Sub for Simd<i64, N> where i64: SimdElement
impl<const N: usize> Sub for Simd<isize, N> where isize: SimdElement
impl<const N: usize> Sub for Simd<u8, N> where u8: SimdElement
impl<const N: usize> Sub for Simd<u16, N> where u16: SimdElement
impl<const N: usize> Sub for Simd<u32, N> where u32: SimdElement
impl<const N: usize> Sub for Simd<u64, N> where u64: SimdElement
impl<const N: usize> Sub for Simd<usize, N> where usize: SimdElement
impl<const N: usize> Sub for Simd<f16, N> where f16: SimdElement
impl<const N: usize> Sub for Simd<f32, N> where f32: SimdElement
impl<const N: usize> Sub for Simd<f64, N> where f64: SimdElement
```

## Traits implemented by `Simd`: `MulAssign` and `Mul`

```rust
impl<T, U, const N: usize> MulAssign<U> for Simd<T, N> where Self: Mul<U, Output = Self>, T: SimdElement
impl<T, const N: usize> Mul<&Simd<T, N>> for Simd<T, N> where T: SimdElement, Simd<T, N>: Mul<Simd<T, N>, Output = Simd<T, N>>
impl<T, const N: usize> Mul<Simd<T, N>> for &Simd<T, N> where T: SimdElement, Simd<T, N>: Mul<Simd<T, N>, Output = Simd<T, N>>
impl<'lhs, 'rhs, T, const N: usize> Mul<&'rhs Simd<T, N>> for &'lhs Simd<T, N> where T: SimdElement, Simd<T, N>: Mul<Simd<T, N>, Output = Simd<T, N>>
impl<const N: usize> Mul for Simd<i8, N> where i8: SimdElement
impl<const N: usize> Mul for Simd<i16, N> where i16: SimdElement
impl<const N: usize> Mul for Simd<i32, N> where i32: SimdElement
impl<const N: usize> Mul for Simd<i64, N> where i64: SimdElement
impl<const N: usize> Mul for Simd<isize, N> where isize: SimdElement
impl<const N: usize> Mul for Simd<u8, N> where u8: SimdElement
impl<const N: usize> Mul for Simd<u16, N> where u16: SimdElement
impl<const N: usize> Mul for Simd<u32, N> where u32: SimdElement
impl<const N: usize> Mul for Simd<u64, N> where u64: SimdElement
impl<const N: usize> Mul for Simd<usize, N> where usize: SimdElement
impl<const N: usize> Mul for Simd<f16, N> where f16: SimdElement
impl<const N: usize> Mul for Simd<f32, N> where f32: SimdElement
impl<const N: usize> Mul for Simd<f64, N> where f64: SimdElement
```

## Traits implemented by `Simd`: `Neg`

```rust
impl<const N: usize> Neg for Simd<f16, N> where f16: SimdElement
impl<const N: usize> Neg for Simd<f32, N> where f32: SimdElement
impl<const N: usize> Neg for Simd<f64, N> where f64: SimdElement
impl<const N: usize> Neg for Simd<i8, N> where i8: SimdElement
impl<const N: usize> Neg for Simd<i16, N> where i16: SimdElement
impl<const N: usize> Neg for Simd<i32, N> where i32: SimdElement
impl<const N: usize> Neg for Simd<i64, N> where i64: SimdElement
impl<const N: usize> Neg for Simd<isize, N> where isize: SimdElement
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L108).
