# Traits implemented by `Rc`

## Operator traits

```rust
impl<T: ?Sized + Unsize<U>, U: ?Sized, A: Allocator> CoerceUnsized<Rc<U, A>> for Rc<T, A>
impl<T: ?Sized + Unsize<U>, U: ?Sized> DispatchFromDyn<Rc<U>> for Rc<T>
impl<T: ?Sized, A: Allocator> Deref for Rc<T, A>
impl<T: ?Sized, A: Allocator> DerefPure for Rc<T, A>
impl<T: ?Sized, A: Allocator> Drop for Rc<T, A>
```

## Conversion traits

```rust
impl From<Rc<[u8]>> for Rc<ByteStr>
impl From<Rc<ByteStr>> for Rc<[u8]>
impl From<CString> for Rc<CStr>
impl From<&CStr> for Rc<CStr>
impl From<&mut CStr> for Rc<CStr>
impl<T> From<T> for Rc<T>
impl<T, const N: usize> From<[T; N]> for Rc<[T]>
impl<T: Clone> From<&[T]> for Rc<[T]>
impl<T: Clone> From<&mut [T]> for Rc<[T]>
impl From<&str> for Rc<str>
impl From<&mut str> for Rc<str>
impl From<String> for Rc<str>
impl<T: ?Sized, A: AllocatorNightly> From<Box<T, A>> for Rc<T, A>
impl<T, A: AllocatorNightly> From<Vec<T, A>> for Rc<[T], A>
impl<'a, B> From<Cow<'a, B>> for Rc<B> where B: ToOwned + ?Sized, Rc<B>: From<&'a B> + From<B::Owned>
impl From<Rc<str>> for Rc<[u8]>
impl<T, A: Allocator, const N: usize> TryFrom<Rc<[T], A>> for Rc<[T; N], A>
impl<T: ?Sized, A: Allocator> Borrow<T> for Rc<T, A>
impl<T: ?Sized, A: Allocator> AsRef<T> for Rc<T, A>
impl<W: LocalWake + 'static> From<Rc<W>> for LocalWaker
impl<W: LocalWake + 'static> From<Rc<W>> for RawWaker
```

## Comparison, cloning, hashing and marker traits

```rust
impl Default for Rc<CStr>
impl<T: ?Sized, A: Allocator> !Send for Rc<T, A>
impl<T: ?Sized, A: Allocator> !Sync for Rc<T, A>
impl<T: ?Sized, A: AllocatorClone> Clone for Rc<T, A>
impl<T: ?Sized, A: AllocatorClone> UseCloned for Rc<T, A>
impl<T: ?Sized, A: AllocatorClone> Share for Rc<T, A>
impl<T: Default> Default for Rc<T>
impl Default for Rc<str>
impl<T> Default for Rc<[T]>
impl<T> Default for Pin<Rc<T>> where T: ?Sized, Rc<T>: Default
impl<T: ?Sized + PartialEq, A: Allocator> PartialEq for Rc<T, A>
impl<T: ?Sized + Eq, A: Allocator> Eq for Rc<T, A>
impl<T: ?Sized + PartialOrd, A: Allocator> PartialOrd for Rc<T, A>
impl<T: ?Sized + Ord, A: Allocator> Ord for Rc<T, A>
impl<T: ?Sized + Hash, A: Allocator> Hash for Rc<T, A>
impl<T: ?Sized, A: Allocator> Unpin for Rc<T, A>
```

## Formatting and error traits

```rust
impl<T: ?Sized + Display, A: Allocator> Display for Rc<T, A>
impl<T: ?Sized + Debug, A: Allocator> Debug for Rc<T, A>
impl<T: ?Sized, A: Allocator> Pointer for Rc<T, A>
```

## Iterator traits

```rust
impl<T> FromIterator<T> for Rc<[T]>
```

## Other traits

```rust
impl<T: RefUnwindSafe + ?Sized, A: Allocator + UnwindSafe + RefUnwindSafe> UnwindSafe for Rc<T, A>
impl<T: RefUnwindSafe + ?Sized, A: Allocator + RefUnwindSafe> RefUnwindSafe for Rc<T, A>
impl<T: ?Sized> CloneFromCell for Rc<T>
impl<T: ?Sized, A: Allocator + 'static> PinSafePointer for Rc<T, A>
impl<T: ?Sized + Allocator, A: Allocator> Allocator for Rc<T, A>
impl<T: Allocator + ?Sized, A: AllocatorClone> AllocatorClone for Rc<T, A>
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L324).
