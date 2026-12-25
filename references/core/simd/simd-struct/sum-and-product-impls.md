# Traits implemented by `Simd`: `Sum` and `Product`

```rust
impl<const N: usize> Sum for Simd<f32, N>
impl<const N: usize> Product for Simd<f32, N>
impl<'a, const N: usize> Sum<&'a Simd<f32, N>> for Simd<f32, N>
impl<'a, const N: usize> Product<&'a Simd<f32, N>> for Simd<f32, N>
impl<const N: usize> Sum for Simd<f64, N>
impl<const N: usize> Product for Simd<f64, N>
impl<'a, const N: usize> Sum<&'a Simd<f64, N>> for Simd<f64, N>
impl<'a, const N: usize> Product<&'a Simd<f64, N>> for Simd<f64, N>
impl<const N: usize> Sum for Simd<u8, N>
impl<const N: usize> Product for Simd<u8, N>
impl<'a, const N: usize> Sum<&'a Simd<u8, N>> for Simd<u8, N>
impl<'a, const N: usize> Product<&'a Simd<u8, N>> for Simd<u8, N>
impl<const N: usize> Sum for Simd<u16, N>
impl<const N: usize> Product for Simd<u16, N>
impl<'a, const N: usize> Sum<&'a Simd<u16, N>> for Simd<u16, N>
impl<'a, const N: usize> Product<&'a Simd<u16, N>> for Simd<u16, N>
impl<const N: usize> Sum for Simd<u32, N>
impl<const N: usize> Product for Simd<u32, N>
impl<'a, const N: usize> Sum<&'a Simd<u32, N>> for Simd<u32, N>
impl<'a, const N: usize> Product<&'a Simd<u32, N>> for Simd<u32, N>
impl<const N: usize> Sum for Simd<u64, N>
impl<const N: usize> Product for Simd<u64, N>
impl<'a, const N: usize> Sum<&'a Simd<u64, N>> for Simd<u64, N>
impl<'a, const N: usize> Product<&'a Simd<u64, N>> for Simd<u64, N>
impl<const N: usize> Sum for Simd<usize, N>
impl<const N: usize> Product for Simd<usize, N>
impl<'a, const N: usize> Sum<&'a Simd<usize, N>> for Simd<usize, N>
impl<'a, const N: usize> Product<&'a Simd<usize, N>> for Simd<usize, N>
impl<const N: usize> Sum for Simd<i8, N>
impl<const N: usize> Product for Simd<i8, N>
impl<'a, const N: usize> Sum<&'a Simd<i8, N>> for Simd<i8, N>
impl<'a, const N: usize> Product<&'a Simd<i8, N>> for Simd<i8, N>
impl<const N: usize> Sum for Simd<i16, N>
impl<const N: usize> Product for Simd<i16, N>
impl<'a, const N: usize> Sum<&'a Simd<i16, N>> for Simd<i16, N>
impl<'a, const N: usize> Product<&'a Simd<i16, N>> for Simd<i16, N>
impl<const N: usize> Sum for Simd<i32, N>
impl<const N: usize> Product for Simd<i32, N>
impl<'a, const N: usize> Sum<&'a Simd<i32, N>> for Simd<i32, N>
impl<'a, const N: usize> Product<&'a Simd<i32, N>> for Simd<i32, N>
impl<const N: usize> Sum for Simd<i64, N>
impl<const N: usize> Product for Simd<i64, N>
impl<'a, const N: usize> Sum<&'a Simd<i64, N>> for Simd<i64, N>
impl<'a, const N: usize> Product<&'a Simd<i64, N>> for Simd<i64, N>
impl<const N: usize> Sum for Simd<isize, N>
impl<const N: usize> Product for Simd<isize, N>
impl<'a, const N: usize> Sum<&'a Simd<isize, N>> for Simd<isize, N>
impl<'a, const N: usize> Product<&'a Simd<isize, N>> for Simd<isize, N>
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L108).
