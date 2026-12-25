# Traits implemented by `array`: comparison, `Default`, formatting and iteration

## Comparison, cloning, hashing and marker traits

```rust
impl<T, const N: usize> StructuralPartialEq for [T; N]
impl<T: ConstParamTy_, const N: usize> ConstParamTy_ for [T; N]
impl<T, U, const N: usize> PartialEq<[U; N]> for [T; N] where T: PartialEq<U>
impl<T, U, const N: usize> PartialEq<[U]> for [T; N] where T: PartialEq<U>
impl<T, U, const N: usize> PartialEq<[U; N]> for [T] where T: PartialEq<U>
impl<T, U, const N: usize> PartialEq<&[U]> for [T; N] where T: PartialEq<U>
impl<T, U, const N: usize> PartialEq<[U; N]> for &[T] where T: PartialEq<U>
impl<T, U, const N: usize> PartialEq<&mut [U]> for [T; N] where T: PartialEq<U>
impl<T, U, const N: usize> PartialEq<[U; N]> for &mut [T] where T: PartialEq<U>
impl<T: Eq, const N: usize> Eq for [T; N]
impl<T: Hash, const N: usize> Hash for [T; N]
impl<T: PartialOrd, const N: usize> PartialOrd for [T; N]
impl<T: Ord, const N: usize> Ord for [T; N]
impl<T: Copy, const N: usize> Copy for [T; N]
impl<T: Clone, const N: usize> Clone for [T; N]
impl<T> Default for [T; 32] where T: Default
impl<T> Default for [T; 31] where T: Default
impl<T> Default for [T; 30] where T: Default
impl<T> Default for [T; 29] where T: Default
impl<T> Default for [T; 28] where T: Default
impl<T> Default for [T; 27] where T: Default
impl<T> Default for [T; 26] where T: Default
impl<T> Default for [T; 25] where T: Default
impl<T> Default for [T; 24] where T: Default
impl<T> Default for [T; 23] where T: Default
impl<T> Default for [T; 22] where T: Default
impl<T> Default for [T; 21] where T: Default
impl<T> Default for [T; 20] where T: Default
impl<T> Default for [T; 19] where T: Default
impl<T> Default for [T; 18] where T: Default
impl<T> Default for [T; 17] where T: Default
impl<T> Default for [T; 16] where T: Default
impl<T> Default for [T; 15] where T: Default
impl<T> Default for [T; 14] where T: Default
impl<T> Default for [T; 13] where T: Default
impl<T> Default for [T; 12] where T: Default
impl<T> Default for [T; 11] where T: Default
impl<T> Default for [T; 10] where T: Default
impl<T> Default for [T; 9] where T: Default
impl<T> Default for [T; 8] where T: Default
impl<T> Default for [T; 7] where T: Default
impl<T> Default for [T; 6] where T: Default
impl<T> Default for [T; 5] where T: Default
impl<T> Default for [T; 4] where T: Default
impl<T> Default for [T; 3] where T: Default
impl<T> Default for [T; 2] where T: Default
impl<T> Default for [T; 1] where T: Default
impl<T> Default for [T; 0]
impl<const N: usize> PartialEq<[u8; N]> for ByteStr
impl<const N: usize> PartialEq<ByteStr> for [u8; N]
impl<const N: usize> PartialEq<&[u8; N]> for ByteStr
impl<const N: usize> PartialEq<ByteStr> for &[u8; N]
```

## Formatting and error traits

```rust
impl<T: Debug, const N: usize> Debug for [T; N]
```

## Iterator traits

```rust
impl<T, const N: usize> !Iterator for [T; N]
impl<T, const N: usize> IntoIterator for [T; N]
impl<'a, T, const N: usize> IntoIterator for &'a [T; N]
impl<'a, T, const N: usize> IntoIterator for &'a mut [T; N]
```

## Other traits

```rust
impl<T: CloneFromCell, const N: usize> CloneFromCell for [T; N]
impl<T, const N: usize> SlicePattern for [T; N]
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L802).
