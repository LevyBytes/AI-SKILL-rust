# Traits implemented by `VecDeque`

## Operator traits

```rust
impl<T, A: Allocator> Drop for VecDeque<T, A>
impl<T, A: Allocator> Index<usize> for VecDeque<T, A>
impl<T, A: Allocator> IndexMut<usize> for VecDeque<T, A>
```

## Conversion traits

```rust
impl<T, A: AllocatorNightly> From<Vec<T, A>> for VecDeque<T, A>
impl<T, A: Allocator> From<VecDeque<T, A>> for Vec<T, A>
impl<T, const N: usize> From<[T; N]> for VecDeque<T>
```

## Comparison, cloning, hashing and marker traits

```rust
impl<T: Clone, A: Allocator + Clone> Clone for VecDeque<T, A>
impl<T> Default for VecDeque<T>
impl<T: PartialEq, A: Allocator> PartialEq for VecDeque<T, A>
impl<T: Eq, A: Allocator> Eq for VecDeque<T, A>
impl<T, U, A: Allocator> PartialEq<Vec<U, A>> for VecDeque<T, A> where T: PartialEq<U>
impl<T, U, A: Allocator> PartialEq<&[U]> for VecDeque<T, A> where T: PartialEq<U>
impl<T, U, A: Allocator> PartialEq<&mut [U]> for VecDeque<T, A> where T: PartialEq<U>
impl<T, U, A: Allocator, const N: usize> PartialEq<[U; N]> for VecDeque<T, A> where T: PartialEq<U>
impl<T, U, A: Allocator, const N: usize> PartialEq<&[U; N]> for VecDeque<T, A> where T: PartialEq<U>
impl<T, U, A: Allocator, const N: usize> PartialEq<&mut [U; N]> for VecDeque<T, A> where T: PartialEq<U>
impl<T: PartialOrd, A: Allocator> PartialOrd for VecDeque<T, A>
impl<T: Ord, A: Allocator> Ord for VecDeque<T, A>
impl<T: Hash, A: Allocator> Hash for VecDeque<T, A>
```

## Formatting and error traits

```rust
impl<T: Debug, A: Allocator> Debug for VecDeque<T, A>
```

## Iterator traits

```rust
impl<T> FromIterator<T> for VecDeque<T>
impl<T, A: Allocator> IntoIterator for VecDeque<T, A>
impl<'a, T, A: Allocator> IntoIterator for &'a VecDeque<T, A>
impl<'a, T, A: Allocator> IntoIterator for &'a mut VecDeque<T, A>
impl<T, A: Allocator> Extend<T> for VecDeque<T, A>
impl<'a, T: 'a + Copy, A: Allocator> Extend<&'a T> for VecDeque<T, A>
```

## Other traits

```rust
impl<A: Allocator> Read for VecDeque<u8, A>
impl<A: Allocator> BufRead for VecDeque<u8, A>
impl<A: Allocator> Write for VecDeque<u8, A>
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L104).
