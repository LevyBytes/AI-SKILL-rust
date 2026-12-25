# Traits implemented by `Box`: formatting, errors, iterators, futures and I/O

## Formatting and error traits

```rust
impl<T: Display + ?Sized, A: Allocator> Display for Box<T, A>
impl<T: Debug + ?Sized, A: Allocator> Debug for Box<T, A>
impl<T: ?Sized, A: Allocator> Pointer for Box<T, A>
impl<E: Error, A: Allocator> Error for Box<E, A>
```

## Iterator traits

```rust
impl<I: Iterator + ?Sized, A: Allocator> Iterator for Box<I, A>
impl<I: DoubleEndedIterator + ?Sized, A: Allocator> DoubleEndedIterator for Box<I, A>
impl<I: ExactSizeIterator + ?Sized, A: Allocator> ExactSizeIterator for Box<I, A>
impl<I: FusedIterator + ?Sized, A: Allocator> FusedIterator for Box<I, A>
impl<T, A: Allocator> !Iterator for Box<[T], A>
impl<'a, T, A: Allocator> !Iterator for &'a Box<[T], A>
impl<'a, T, A: Allocator> !Iterator for &'a mut Box<[T], A>
impl<T, A: Allocator> IntoIterator for Box<[T], A>
impl<'a, T, A: Allocator> IntoIterator for &'a Box<[T], A>
impl<'a, T, A: Allocator> IntoIterator for &'a mut Box<[T], A>
impl<T> FromIterator<T> for Box<[T]>
impl FromIterator<char> for Box<str>
impl<'a> FromIterator<&'a char> for Box<str>
impl<'a> FromIterator<&'a str> for Box<str>
impl FromIterator<String> for Box<str>
impl<A: Allocator> FromIterator<Box<str, A>> for Box<str>
impl<'a> FromIterator<Cow<'a, str>> for Box<str>
impl<I, const N: usize, A: Allocator> !Iterator for Box<[I; N], A>
impl<'a, const N: usize, I, A: Allocator> !Iterator for &'a Box<[I; N], A>
impl<'a, const N: usize, I, A: Allocator> !Iterator for &'a mut Box<[I; N], A>
impl<'a, T, const N: usize, A: Allocator> IntoIterator for &'a Box<[T; N], A>
impl<'a, T, const N: usize, A: Allocator> IntoIterator for &'a mut Box<[T; N], A>
impl<T, const N: usize, A: Allocator> IntoIterator for Box<[T; N], A>
impl<A: Allocator> FromIterator<Box<str, A>> for String
impl<A: Allocator> Extend<Box<str, A>> for String
```

## Other traits

```rust
impl<S: ?Sized + AsyncIterator + Unpin> AsyncIterator for Box<S>
impl<T: ?Sized, A: StaticAllocator> PinSafePointer for Box<T, A>
impl<F: ?Sized + Future + Unpin, A: Allocator> Future for Box<F, A>
impl<T: ?Sized + Allocator, A: Allocator> Allocator for Box<T, A>
impl<R: Rng + ?Sized, A: Allocator> Rng for Box<R, A>
impl<R: Read + ?Sized, A: Allocator> Read for Box<R, A>
impl<W: Write + ?Sized, A: Allocator> Write for Box<W, A>
impl<S: Seek + ?Sized, A: Allocator> Seek for Box<S, A>
impl<B: BufRead + ?Sized, A: Allocator> BufRead for Box<B, A>
```

Source: [`boxed.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/boxed.rs#L243).
