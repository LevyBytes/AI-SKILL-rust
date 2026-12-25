# Traits implemented by `array`: indexing and conversion

## Operator traits

```rust
impl<T, I, const N: usize> Index<I> for [T; N] where [T]: Index<I>
impl<T, I, const N: usize> IndexMut<I> for [T; N] where [T]: IndexMut<I>
```

## Conversion traits

```rust
impl<T, const N: usize> From<[MaybeUninit<T>; N]> for MaybeUninit<[T; N]>
impl<T, const N: usize> AsRef<[MaybeUninit<T>; N]> for MaybeUninit<[T; N]>
impl<T, const N: usize> AsMut<[MaybeUninit<T>; N]> for MaybeUninit<[T; N]>
impl<T, const N: usize> From<MaybeUninit<[T; N]>> for [MaybeUninit<T>; N]
impl<T, const N: usize> AsRef<[T]> for [T; N]
impl<T, const N: usize> AsMut<[T]> for [T; N]
impl<T, const N: usize> Borrow<[T]> for [T; N]
impl<T, const N: usize> BorrowMut<[T]> for [T; N]
impl<T, const N: usize> TryFrom<&[T]> for [T; N] where T: Copy
impl<T, const N: usize> TryFrom<&mut [T]> for [T; N] where T: Copy
impl<'a, T, const N: usize> TryFrom<&'a [T]> for &'a [T; N]
impl<'a, T, const N: usize> TryFrom<&'a mut [T]> for &'a mut [T; N]
impl<T, const N: usize> AsRef<[Cell<T>; N]> for Cell<[T; N]>
impl From<[u8; 4]> for Ipv4Addr
impl From<[u8; 4]> for IpAddr
impl From<[u8; 16]> for Ipv6Addr
impl From<[u16; 8]> for Ipv6Addr
impl From<[u8; 16]> for IpAddr
impl From<[u16; 8]> for IpAddr
impl<const N: usize> Pattern for [char; N]
impl<'b, const N: usize> Pattern for &'b [char; N]
impl<T> From<[T; N]> for (T₁, T₂, …, Tₙ)
impl<T> From<(T₁, T₂, …, Tₙ)> for [T; N]
impl<T, const N: usize> From<[bool; N]> for Mask<T, N> where T: MaskElement
impl<T, const N: usize> From<Mask<T, N>> for [bool; N] where T: MaskElement
impl<T, const N: usize> AsRef<[T; N]> for Simd<T, N> where T: SimdElement
impl<T, const N: usize> AsMut<[T; N]> for Simd<T, N> where T: SimdElement
impl<T, const N: usize> From<[T; N]> for Simd<T, N> where T: SimdElement
impl<T, const N: usize> From<Simd<T, N>> for [T; N] where T: SimdElement
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L802).
