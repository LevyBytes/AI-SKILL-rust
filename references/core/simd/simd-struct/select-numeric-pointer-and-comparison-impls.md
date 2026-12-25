# Traits implemented by `Simd`: `Select`, `SimdFloat`, `SimdInt`, `SimdUint`, the pointer traits and the comparison traits

```rust
impl<T, U, const N: usize> Select<Simd<T, N>> for Mask<U, N> where T: SimdElement, U: MaskElement
impl<T, const N: usize> Select<Simd<T, N>> for u64 where T: SimdElement
impl<const N: usize> SimdFloat for Simd<f16, N>
impl<const N: usize> SimdFloat for Simd<f32, N>
impl<const N: usize> SimdFloat for Simd<f64, N>
impl<const N: usize> SimdInt for Simd<i8, N>
impl<const N: usize> SimdInt for Simd<i16, N>
impl<const N: usize> SimdInt for Simd<i32, N>
impl<const N: usize> SimdInt for Simd<i64, N>
impl<const N: usize> SimdInt for Simd<isize, N>
impl<const N: usize> SimdUint for Simd<u8, N>
impl<const N: usize> SimdUint for Simd<u16, N>
impl<const N: usize> SimdUint for Simd<u32, N>
impl<const N: usize> SimdUint for Simd<u64, N>
impl<const N: usize> SimdUint for Simd<usize, N>
impl<T, const N: usize> SimdConstPtr for Simd<*const T, N>
impl<T, const N: usize> SimdMutPtr for Simd<*mut T, N>
impl<const N: usize> SimdPartialEq for Simd<f16, N>
impl<const N: usize> SimdPartialEq for Simd<f32, N>
impl<const N: usize> SimdPartialEq for Simd<f64, N>
impl<const N: usize> SimdPartialEq for Simd<u8, N>
impl<const N: usize> SimdPartialEq for Simd<u16, N>
impl<const N: usize> SimdPartialEq for Simd<u32, N>
impl<const N: usize> SimdPartialEq for Simd<u64, N>
impl<const N: usize> SimdPartialEq for Simd<usize, N>
impl<const N: usize> SimdPartialEq for Simd<i8, N>
impl<const N: usize> SimdPartialEq for Simd<i16, N>
impl<const N: usize> SimdPartialEq for Simd<i32, N>
impl<const N: usize> SimdPartialEq for Simd<i64, N>
impl<const N: usize> SimdPartialEq for Simd<isize, N>
impl<T, const N: usize> SimdPartialEq for Simd<*const T, N>
impl<T, const N: usize> SimdPartialEq for Simd<*mut T, N>
impl<const N: usize> SimdPartialOrd for Simd<u8, N>
impl<const N: usize> SimdPartialOrd for Simd<u16, N>
impl<const N: usize> SimdPartialOrd for Simd<u32, N>
impl<const N: usize> SimdPartialOrd for Simd<u64, N>
impl<const N: usize> SimdPartialOrd for Simd<usize, N>
impl<const N: usize> SimdPartialOrd for Simd<i8, N>
impl<const N: usize> SimdPartialOrd for Simd<i16, N>
impl<const N: usize> SimdPartialOrd for Simd<i32, N>
impl<const N: usize> SimdPartialOrd for Simd<i64, N>
impl<const N: usize> SimdPartialOrd for Simd<isize, N>
impl<const N: usize> SimdPartialOrd for Simd<f16, N>
impl<const N: usize> SimdPartialOrd for Simd<f32, N>
impl<const N: usize> SimdPartialOrd for Simd<f64, N>
impl<T, const N: usize> SimdPartialOrd for Simd<*const T, N>
impl<T, const N: usize> SimdPartialOrd for Simd<*mut T, N>
impl<const N: usize> SimdOrd for Simd<u8, N>
impl<const N: usize> SimdOrd for Simd<u16, N>
impl<const N: usize> SimdOrd for Simd<u32, N>
impl<const N: usize> SimdOrd for Simd<u64, N>
impl<const N: usize> SimdOrd for Simd<usize, N>
impl<const N: usize> SimdOrd for Simd<i8, N>
impl<const N: usize> SimdOrd for Simd<i16, N>
impl<const N: usize> SimdOrd for Simd<i32, N>
impl<const N: usize> SimdOrd for Simd<i64, N>
impl<const N: usize> SimdOrd for Simd<isize, N>
impl<T, const N: usize> SimdOrd for Simd<*const T, N>
impl<T, const N: usize> SimdOrd for Simd<*mut T, N>
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L108).
