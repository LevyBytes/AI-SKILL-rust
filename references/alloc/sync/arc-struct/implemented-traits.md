# Traits implemented by `Arc`

## Operator traits

```rust
impl<T: ?Sized + Unsize<U>, U: ?Sized, A: Allocator> CoerceUnsized<Arc<U, A>> for Arc<T, A>
impl<T: ?Sized + Unsize<U>, U: ?Sized> DispatchFromDyn<Arc<U>> for Arc<T>
impl<T: ?Sized, A: Allocator> Deref for Arc<T, A>
impl<T: ?Sized, A: Allocator> DerefPure for Arc<T, A>
impl<T: ?Sized, A: Allocator> Drop for Arc<T, A>
```

## Conversion traits

```rust
impl From<Arc<[u8]>> for Arc<ByteStr>
impl From<Arc<ByteStr>> for Arc<[u8]>
impl From<CString> for Arc<CStr>
impl From<&CStr> for Arc<CStr>
impl From<&mut CStr> for Arc<CStr>
impl<T> From<T> for Arc<T>
impl<T, const N: usize> From<[T; N]> for Arc<[T]>
impl<T: Clone> From<&[T]> for Arc<[T]>
impl<T: Clone> From<&mut [T]> for Arc<[T]>
impl From<&str> for Arc<str>
impl From<&mut str> for Arc<str>
impl From<String> for Arc<str>
impl<T: ?Sized, A: AllocatorNightly> From<Box<T, A>> for Arc<T, A>
impl<T, A: AllocatorNightly> From<Vec<T, A>> for Arc<[T], A>
impl<'a, B> From<Cow<'a, B>> for Arc<B> where B: ToOwned + ?Sized, Arc<B>: From<&'a B> + From<B::Owned>
impl From<Arc<str>> for Arc<[u8]>
impl<T, A: Allocator, const N: usize> TryFrom<Arc<[T], A>> for Arc<[T; N], A>
impl<T: ?Sized, A: Allocator> Borrow<T> for Arc<T, A>
impl<T: ?Sized, A: Allocator> AsRef<T> for Arc<T, A>
impl<W: Wake + Send + Sync + 'static> From<Arc<W>> for Waker
impl<W: Wake + Send + Sync + 'static> From<Arc<W>> for RawWaker
```

## Comparison, cloning, hashing and marker traits

```rust
impl<T: ?Sized + Sync + Send, A: Allocator + Send + Sync> Send for Arc<T, A>
impl<T: ?Sized + Sync + Send, A: Allocator + Send + Sync> Sync for Arc<T, A>
impl<T: ?Sized, A: AllocatorClone> Clone for Arc<T, A>
impl<T: ?Sized, A: AllocatorClone> UseCloned for Arc<T, A>
impl<T: ?Sized, A: AllocatorClone> Share for Arc<T, A>
impl<T: ?Sized + PartialEq, A: Allocator> PartialEq for Arc<T, A>
impl<T: ?Sized + PartialOrd, A: Allocator> PartialOrd for Arc<T, A>
impl<T: ?Sized + Ord, A: Allocator> Ord for Arc<T, A>
impl<T: ?Sized + Eq, A: Allocator> Eq for Arc<T, A>
impl<T: Default> Default for Arc<T>
impl Default for Arc<str>
impl Default for Arc<CStr>
impl<T> Default for Arc<[T]>
impl<T> Default for Pin<Arc<T>> where T: ?Sized, Arc<T>: Default
impl<T: ?Sized + Hash, A: Allocator> Hash for Arc<T, A>
impl<T: ?Sized, A: Allocator> Unpin for Arc<T, A>
```

## Formatting and error traits

```rust
impl<T: ?Sized + Display, A: Allocator> Display for Arc<T, A>
impl<T: ?Sized + Debug, A: Allocator> Debug for Arc<T, A>
impl<T: ?Sized, A: Allocator> Pointer for Arc<T, A>
impl<T: Error + ?Sized> Error for Arc<T>
```

## Iterator traits

```rust
impl<T> FromIterator<T> for Arc<[T]>
```

## Other traits

```rust
impl<R> Read for Arc<R> where for<'a> &'a R: Read, R: IoHandle + Read + ?Sized
impl<W> Write for Arc<W> where for<'a> &'a W: Write, W: IoHandle + Write + ?Sized
impl<S> Seek for Arc<S> where for<'a> &'a S: Seek, S: IoHandle + Seek + ?Sized
impl<T: RefUnwindSafe + ?Sized, A: Allocator + UnwindSafe + RefUnwindSafe> UnwindSafe for Arc<T, A>
impl<T: ?Sized> CloneFromCell for Arc<T>
impl<T: ?Sized, A: Allocator + 'static> PinSafePointer for Arc<T, A>
impl<T: ?Sized + Allocator, A: Allocator> Allocator for Arc<T, A>
impl<T: Allocator + ?Sized, A: AllocatorClone> AllocatorClone for Arc<T, A>
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L274).
