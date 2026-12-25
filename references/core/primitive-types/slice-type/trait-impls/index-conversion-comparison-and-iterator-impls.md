# Traits implemented by `slice`: indexing, conversion, comparison, formatting and iteration

## Trait Implementations

Some traits are implemented for slices if the element type implements
that trait. This includes [`Eq`](../../../cmp/eq-trait-and-derive.md), [`Hash`](../../../hash/hash-trait/hash-trait.md) and [`Ord`](../../../cmp/ord-trait/ord-trait-and-corollaries.md).

## Implemented traits

### Operator traits

```rust
impl<T, I> Index<I> for [T] where I: SliceIndex<[T]>
impl<T, I> IndexMut<I> for [T] where I: SliceIndex<[T]>
```

### Conversion traits

```rust
impl<T, const N: usize> AsRef<[MaybeUninit<T>]> for MaybeUninit<[T; N]>
impl<T, const N: usize> AsMut<[MaybeUninit<T>]> for MaybeUninit<[T; N]>
impl<T> AsRef<[T]> for [T]
impl<T> AsMut<[T]> for [T]
impl<T, const N: usize> AsRef<[T]> for [T; N]
impl<T, const N: usize> AsMut<[T]> for [T; N]
impl<T, const N: usize> Borrow<[T]> for [T; N]
impl<T, const N: usize> BorrowMut<[T]> for [T; N]
impl<T, const N: usize> TryFrom<&[T]> for [T; N] where T: Copy
impl<T, const N: usize> TryFrom<&mut [T]> for [T; N] where T: Copy
impl<'a, T, const N: usize> TryFrom<&'a [T]> for &'a [T; N]
impl<'a, T, const N: usize> TryFrom<&'a mut [T]> for &'a mut [T; N]
impl AsRef<[u8]> for ByteStr
impl AsMut<[u8]> for ByteStr
impl Borrow<[u8]> for ByteStr
impl BorrowMut<[u8]> for ByteStr
impl<T, const N: usize> AsRef<[Cell<T>]> for Cell<[T; N]>
impl<T> AsRef<[Cell<T>]> for Cell<[T]>
impl<'data, T: Copy> From<&'data mut [T]> for BorrowedBuf<'data, T>
impl<'data, T: Copy> From<&'data mut [MaybeUninit<T>]> for BorrowedBuf<'data, T>
impl<T> AsRef<[T]> for Iter<'_, T>
impl<T> AsRef<[T]> for IterMut<'_, T>
impl<'b> Pattern for &'b [char]
impl AsRef<[u8]> for str
impl<T, const N: usize> AsRef<[T]> for Simd<T, N> where T: SimdElement
impl<T, const N: usize> AsMut<[T]> for Simd<T, N> where T: SimdElement
impl<T, const N: usize> TryFrom<&[T]> for Simd<T, N> where T: SimdElement
impl<T, const N: usize> TryFrom<&mut [T]> for Simd<T, N> where T: SimdElement
```

### Comparison, cloning, hashing and marker traits

```rust
impl<T: Clone> CloneToUninit for [T]
impl<T> StructuralPartialEq for [T]
impl<T: ConstParamTy_> ConstParamTy_ for [T]
impl<T, U, const N: usize> PartialEq<[U]> for [T; N] where T: PartialEq<U>
impl<T, U, const N: usize> PartialEq<[U; N]> for [T] where T: PartialEq<U>
impl<T, U, const N: usize> PartialEq<&[U]> for [T; N] where T: PartialEq<U>
impl<T, U, const N: usize> PartialEq<[U; N]> for &[T] where T: PartialEq<U>
impl<T, U, const N: usize> PartialEq<&mut [U]> for [T; N] where T: PartialEq<U>
impl<T, U, const N: usize> PartialEq<[U; N]> for &mut [T] where T: PartialEq<U>
impl PartialEq<[u8]> for ByteStr
impl PartialEq<ByteStr> for [u8]
impl PartialEq<&[u8]> for ByteStr
impl PartialEq<ByteStr> for &[u8]
impl<T: Hash> Hash for [T]
impl<T, U> PartialEq<[U]> for [T] where T: PartialEq<U>
impl<T: Eq> Eq for [T]
impl<T: Ord> Ord for [T]
impl<T: PartialOrd> PartialOrd for [T]
impl<T> Default for &[T]
impl<T> Default for &mut [T]
```

### Formatting and error traits

```rust
impl<T: Debug> Debug for [T]
```

### Iterator traits

```rust
impl<T> !Iterator for [T]
impl<'a, T> IntoIterator for &'a [T]
impl<'a, T> IntoIterator for &'a mut [T]
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L916).
