# Traits implemented by `Mask`: operators, conversions, comparisons and `Select`

## Operator traits

```rust
impl<T, const N: usize> BitAnd for Mask<T, N> where T: MaskElement
impl<T, const N: usize> BitAnd<bool> for Mask<T, N> where T: MaskElement
impl<T, const N: usize> BitAnd<Mask<T, N>> for bool where T: MaskElement
impl<T, const N: usize> BitOr for Mask<T, N> where T: MaskElement
impl<T, const N: usize> BitOr<bool> for Mask<T, N> where T: MaskElement
impl<T, const N: usize> BitOr<Mask<T, N>> for bool where T: MaskElement
impl<T, const N: usize> BitXor for Mask<T, N> where T: MaskElement
impl<T, const N: usize> BitXor<bool> for Mask<T, N> where T: MaskElement
impl<T, const N: usize> BitXor<Mask<T, N>> for bool where T: MaskElement
impl<T, const N: usize> Not for Mask<T, N> where T: MaskElement
impl<T, const N: usize> BitAndAssign for Mask<T, N> where T: MaskElement
impl<T, const N: usize> BitAndAssign<bool> for Mask<T, N> where T: MaskElement
impl<T, const N: usize> BitOrAssign for Mask<T, N> where T: MaskElement
impl<T, const N: usize> BitOrAssign<bool> for Mask<T, N> where T: MaskElement
impl<T, const N: usize> BitXorAssign for Mask<T, N> where T: MaskElement
impl<T, const N: usize> BitXorAssign<bool> for Mask<T, N> where T: MaskElement
```

## Conversion traits

```rust
impl<T, const N: usize> From<[bool; N]> for Mask<T, N> where T: MaskElement
impl<T, const N: usize> From<Mask<T, N>> for [bool; N] where T: MaskElement
impl<const N: usize> From<Mask<i8, N>> for Mask<i16, N>
impl<const N: usize> From<Mask<i8, N>> for Mask<i32, N>
impl<const N: usize> From<Mask<i8, N>> for Mask<i64, N>
impl<const N: usize> From<Mask<i8, N>> for Mask<isize, N>
impl<const N: usize> From<Mask<i16, N>> for Mask<i32, N>
impl<const N: usize> From<Mask<i16, N>> for Mask<i64, N>
impl<const N: usize> From<Mask<i16, N>> for Mask<isize, N>
impl<const N: usize> From<Mask<i16, N>> for Mask<i8, N>
impl<const N: usize> From<Mask<i32, N>> for Mask<i64, N>
impl<const N: usize> From<Mask<i32, N>> for Mask<isize, N>
impl<const N: usize> From<Mask<i32, N>> for Mask<i8, N>
impl<const N: usize> From<Mask<i32, N>> for Mask<i16, N>
impl<const N: usize> From<Mask<i64, N>> for Mask<isize, N>
impl<const N: usize> From<Mask<i64, N>> for Mask<i8, N>
impl<const N: usize> From<Mask<i64, N>> for Mask<i16, N>
impl<const N: usize> From<Mask<i64, N>> for Mask<i32, N>
impl<const N: usize> From<Mask<isize, N>> for Mask<i8, N>
impl<const N: usize> From<Mask<isize, N>> for Mask<i16, N>
impl<const N: usize> From<Mask<isize, N>> for Mask<i32, N>
impl<const N: usize> From<Mask<isize, N>> for Mask<i64, N>
```

## Comparison, cloning, hashing and marker traits

```rust
impl<T, const N: usize> Copy for Mask<T, N> where T: MaskElement
impl<T, const N: usize> Clone for Mask<T, N> where T: MaskElement
impl<T, const N: usize> Default for Mask<T, N> where T: MaskElement
impl<T, const N: usize> PartialEq for Mask<T, N> where T: MaskElement + PartialEq
impl<T, const N: usize> PartialOrd for Mask<T, N> where T: MaskElement + PartialOrd
```

## Formatting and error traits

```rust
impl<T, const N: usize> Debug for Mask<T, N> where T: MaskElement + Debug
```

## Other traits

```rust
impl<T, U, const N: usize> Select<Simd<T, N>> for Mask<U, N> where T: SimdElement, U: MaskElement
impl<T, U, const N: usize> Select<Mask<T, N>> for Mask<U, N> where T: MaskElement, U: MaskElement
impl<T, const N: usize> Select<Mask<T, N>> for u64 where T: MaskElement
impl<const N: usize> SimdPartialEq for Mask<i8, N>
impl<const N: usize> SimdPartialEq for Mask<i16, N>
impl<const N: usize> SimdPartialEq for Mask<i32, N>
impl<const N: usize> SimdPartialEq for Mask<i64, N>
impl<const N: usize> SimdPartialEq for Mask<isize, N>
impl<const N: usize> SimdPartialOrd for Mask<i8, N>
impl<const N: usize> SimdOrd for Mask<i8, N>
impl<const N: usize> SimdPartialOrd for Mask<i16, N>
impl<const N: usize> SimdOrd for Mask<i16, N>
impl<const N: usize> SimdPartialOrd for Mask<i32, N>
impl<const N: usize> SimdOrd for Mask<i32, N>
impl<const N: usize> SimdPartialOrd for Mask<i64, N>
impl<const N: usize> SimdOrd for Mask<i64, N>
impl<const N: usize> SimdPartialOrd for Mask<isize, N>
impl<const N: usize> SimdOrd for Mask<isize, N>
```

Source: [`masks.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/masks.rs#L128).
