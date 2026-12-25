# Traits implemented by `Box`: operators, conversions, comparison and markers

## Operator traits

```rust
impl<T: ?Sized, A: Allocator> Drop for Box<T, A>
impl<T: ?Sized, A: Allocator> Deref for Box<T, A>
impl<T: ?Sized, A: Allocator> DerefMut for Box<T, A>
impl<T: ?Sized, A: Allocator> DerefPure for Box<T, A>
impl<Args: Tuple, F: FnOnce<Args> + ?Sized, A: Allocator> FnOnce<Args> for Box<F, A>
impl<Args: Tuple, F: FnMut<Args> + ?Sized, A: Allocator> FnMut<Args> for Box<F, A>
impl<Args: Tuple, F: Fn<Args> + ?Sized, A: Allocator> Fn<Args> for Box<F, A>
impl<Args: Tuple, F: AsyncFnOnce<Args> + ?Sized, A: Allocator> AsyncFnOnce<Args> for Box<F, A>
impl<Args: Tuple, F: AsyncFnMut<Args> + ?Sized, A: Allocator> AsyncFnMut<Args> for Box<F, A>
impl<Args: Tuple, F: AsyncFn<Args> + ?Sized, A: Allocator> AsyncFn<Args> for Box<F, A>
impl<T: ?Sized + Unsize<U>, U: ?Sized, A: Allocator> CoerceUnsized<Box<U, A>> for Box<T, A>
impl<T: ?Sized + Unsize<U>, U: ?Sized> DispatchFromDyn<Box<U>> for Box<T, Global>
impl<G: ?Sized + Coroutine<R> + Unpin, R, A: Allocator> Coroutine<R> for Box<G, A>
impl<G: ?Sized + Coroutine<R>, R, A> Coroutine<R> for Pin<Box<G, A>> where A: 'static + Allocator
```

## Conversion traits

```rust
impl<T> From<T> for Box<T>
impl<T: ?Sized, A> From<Box<T, A>> for Pin<Box<T, A>> where A: StaticAllocator + Allocator
impl<T: Clone> From<&[T]> for Box<[T]>
impl<T: Clone> From<&mut [T]> for Box<[T]>
impl<T: Clone> From<Cow<'_, [T]>> for Box<[T]>
impl From<&str> for Box<str>
impl From<&mut str> for Box<str>
impl From<Cow<'_, str>> for Box<str>
impl<A: Allocator> From<Box<str, A>> for Box<[u8], A>
impl<T, const N: usize> From<[T; N]> for Box<[T]>
impl<T, const N: usize, A: Allocator> TryFrom<Box<[T], A>> for Box<[T; N], A>
impl<T, const N: usize, A: Allocator> TryFrom<Vec<T, A>> for Box<[T; N], A>
impl<'a, E: Error + 'a> From<E> for Box<dyn Error + 'a>
impl<'a, E: Error + Send + Sync + 'a> From<E> for Box<dyn Error + Send + Sync + 'a>
impl<'a> From<String> for Box<dyn Error + Send + Sync + 'a>
impl<'a> From<String> for Box<dyn Error + 'a>
impl<'a> From<&str> for Box<dyn Error + Send + Sync + 'a>
impl<'a> From<&str> for Box<dyn Error + 'a>
impl<'a, 'b> From<Cow<'b, str>> for Box<dyn Error + Send + Sync + 'a>
impl<'a, 'b> From<Cow<'b, str>> for Box<dyn Error + 'a>
impl<T: ?Sized, A: Allocator> Borrow<T> for Box<T, A>
impl<T: ?Sized, A: Allocator> BorrowMut<T> for Box<T, A>
impl<T: ?Sized, A: Allocator> AsRef<T> for Box<T, A>
impl<T: ?Sized, A: Allocator> AsMut<T> for Box<T, A>
impl From<Box<[u8]>> for Box<ByteStr>
impl From<Box<ByteStr>> for Box<[u8]>
impl From<&CStr> for Box<CStr>
impl From<&mut CStr> for Box<CStr>
impl From<Cow<'_, CStr>> for Box<CStr>
impl From<Box<CStr>> for CString
impl From<CString> for Box<CStr>
impl<T: ?Sized, A: AllocatorNightly> From<Box<T, A>> for Rc<T, A>
impl From<Box<str>> for String
impl From<String> for Box<str>
impl<T: ?Sized, A: AllocatorNightly> From<Box<T, A>> for Arc<T, A>
impl<T, A: Allocator> From<Box<[T], A>> for Vec<T, A>
impl<T, A: Allocator> From<Vec<T, A>> for Box<[T], A>
```

## Comparison, cloning, hashing and marker traits

```rust
impl<T: Default> Default for Box<T>
impl<T> Default for Box<[T]>
impl Default for Box<str>
impl<T> Default for Pin<Box<T>> where T: ?Sized, Box<T>: Default
impl<T: Clone, A: Allocator + Clone> Clone for Box<T, A>
impl<T: Clone, A: Allocator + Clone> Clone for Box<[T], A>
impl<A: Allocator + Clone> Clone for Box<str, A>
impl<T: ?Sized + PartialEq, A: Allocator> PartialEq for Box<T, A>
impl<T: ?Sized + PartialOrd, A: Allocator> PartialOrd for Box<T, A>
impl<T: ?Sized + Ord, A: Allocator> Ord for Box<T, A>
impl<T: ?Sized + Eq, A: Allocator> Eq for Box<T, A>
impl<T: ?Sized + Hash, A: Allocator> Hash for Box<T, A>
impl<T: ?Sized + Hasher, A: Allocator> Hasher for Box<T, A>
impl<T: ?Sized, A: Allocator> Unpin for Box<T, A>
impl<A: Allocator + Clone> Clone for Box<ByteStr, A>
impl<A: Allocator + Clone> Clone for Box<CStr, A>
impl Default for Box<CStr>
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L243).
