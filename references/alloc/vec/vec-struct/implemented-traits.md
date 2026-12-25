# Traits implemented by `Vec`

## Operator traits

```rust
impl<T, A: Allocator> Deref for Vec<T, A>
impl<T, A: Allocator> DerefMut for Vec<T, A>
impl<T, A: Allocator> DerefPure for Vec<T, A>
impl<T, I: SliceIndex<[T]>, A: Allocator> Index<I> for Vec<T, A>
impl<T, I: SliceIndex<[T]>, A: Allocator> IndexMut<I> for Vec<T, A>
impl<T, A: Allocator> Drop for Vec<T, A>
```

## Conversion traits

```rust
impl<T, const N: usize, A: Allocator> TryFrom<Vec<T, A>> for Box<[T; N], A>
impl From<ByteString> for Vec<u8>
impl<T: Ord, A: AllocatorNightly> From<Vec<T, A>> for BinaryHeap<T, A>
impl<T, A: Allocator> From<BinaryHeap<T, A>> for Vec<T, A>
impl<T, A: AllocatorNightly> From<Vec<T, A>> for VecDeque<T, A>
impl<T, A: Allocator> From<VecDeque<T, A>> for Vec<T, A>
impl From<CString> for Vec<u8>
impl From<Vec<NonZero<u8>>> for CString
impl<T, A: AllocatorNightly> From<Vec<T, A>> for Rc<[T], A>
impl<T, A: Allocator> Borrow<[T]> for Vec<T, A>
impl<T, A: Allocator> BorrowMut<[T]> for Vec<T, A>
impl From<String> for Vec<u8>
impl TryFrom<Vec<u8>> for String
impl<T, A: AllocatorNightly> From<Vec<T, A>> for Arc<[T], A>
impl<'a, T: Clone> From<Vec<T>> for Cow<'a, [T]>
impl<'a, T: Clone> From<&'a Vec<T>> for Cow<'a, [T]>
impl<T, A: Allocator> AsRef<Vec<T, A>> for Vec<T, A>
impl<T, A: Allocator> AsMut<Vec<T, A>> for Vec<T, A>
impl<T, A: Allocator> AsRef<[T]> for Vec<T, A>
impl<T, A: Allocator> AsMut<[T]> for Vec<T, A>
impl<T: Clone> From<&[T]> for Vec<T>
impl<T: Clone> From<&mut [T]> for Vec<T>
impl<T: Clone, const N: usize> From<&[T; N]> for Vec<T>
impl<T: Clone, const N: usize> From<&mut [T; N]> for Vec<T>
impl<T, const N: usize> From<[T; N]> for Vec<T>
impl<'a, T> From<Cow<'a, [T]>> for Vec<T> where [T]: ToOwned<Owned = Vec<T>>
impl<T, A: Allocator> From<Box<[T], A>> for Vec<T, A>
impl<T, A: Allocator> From<Vec<T, A>> for Box<[T], A>
impl From<&str> for Vec<u8>
impl<T, A: Allocator, const N: usize> TryFrom<Vec<T, A>> for [T; N]
```

## Comparison, cloning, hashing and marker traits

```rust
impl PartialEq<Vec<u8>> for ByteString
impl PartialEq<ByteString> for Vec<u8>
impl PartialEq<Vec<u8>> for ByteStr
impl PartialEq<ByteStr> for Vec<u8>
impl<T, U, A: Allocator> PartialEq<Vec<U, A>> for VecDeque<T, A> where T: PartialEq<U>
impl<T, U, A1: Allocator, A2: Allocator> PartialEq<Vec<U, A2>> for Vec<T, A1> where T: PartialEq<U>
impl<T, U, A: Allocator> PartialEq<&[U]> for Vec<T, A> where T: PartialEq<U>
impl<T, U, A: Allocator> PartialEq<&mut [U]> for Vec<T, A> where T: PartialEq<U>
impl<T, U, A: Allocator> PartialEq<Vec<U, A>> for &[T] where T: PartialEq<U>
impl<T, U, A: Allocator> PartialEq<Vec<U, A>> for &mut [T] where T: PartialEq<U>
impl<T, U, A: Allocator> PartialEq<[U]> for Vec<T, A> where T: PartialEq<U>
impl<T, U, A: Allocator> PartialEq<Vec<U, A>> for [T] where T: PartialEq<U>
impl<T, U, A: Allocator> PartialEq<Vec<U, A>> for Cow<'_, [T]> where T: PartialEq<U> + Clone
impl<T, U, A: Allocator> PartialEq<Cow<'_, [U]>> for Vec<T, A> where T: PartialEq<U>, U: Clone
impl<T, U, A: Allocator, const N: usize> PartialEq<[U; N]> for Vec<T, A> where T: PartialEq<U>
impl<T, U, A: Allocator, const N: usize> PartialEq<&[U; N]> for Vec<T, A> where T: PartialEq<U>
impl<T: Clone, A: Allocator + Clone> Clone for Vec<T, A>
impl<T: Hash, A: Allocator> Hash for Vec<T, A>
impl<T, A1, A2> PartialOrd<Vec<T, A2>> for Vec<T, A1> where T: PartialOrd, A1: Allocator, A2: Allocator
impl<T: Eq, A: Allocator> Eq for Vec<T, A>
impl<T: Ord, A: Allocator> Ord for Vec<T, A>
impl<T> Default for Vec<T>
```

## Formatting and error traits

```rust
impl<T: Debug, A: Allocator> Debug for Vec<T, A>
```

## Iterator traits

```rust
impl<T> FromIterator<T> for Vec<T>
impl<T, A: Allocator> IntoIterator for Vec<T, A>
impl<'a, T, A: Allocator> IntoIterator for &'a Vec<T, A>
impl<'a, T, A: Allocator> IntoIterator for &'a mut Vec<T, A>
impl<T, A: Allocator> Extend<T> for Vec<T, A>
impl<'a, T: Copy + 'a, A: Allocator> Extend<&'a T> for Vec<T, A>
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L442).
