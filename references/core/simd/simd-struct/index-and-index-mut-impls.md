# Traits implemented by `Simd`: `Index` and `IndexMut`

```rust
impl<I, T, const N: usize> Index<I> for Simd<T, N> where T: SimdElement, I: SliceIndex<[T]>
impl<I, T, const N: usize> IndexMut<I> for Simd<T, N> where T: SimdElement, I: SliceIndex<[T]>
```

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L108).
