# Traits implemented by `UniqueArc`

## Operator traits

```rust
impl<T: ?Sized + Unsize<U>, U: ?Sized, A: Allocator> CoerceUnsized<UniqueArc<U, A>> for UniqueArc<T, A>
impl<T: ?Sized + Unsize<U>, U: ?Sized> DispatchFromDyn<UniqueArc<U>> for UniqueArc<T>
impl<T: ?Sized, A: Allocator> Deref for UniqueArc<T, A>
impl<T: ?Sized, A: Allocator> DerefMut for UniqueArc<T, A>
impl<T: ?Sized, A: Allocator> DerefPure for UniqueArc<T, A>
impl<T: ?Sized, A: Allocator> Drop for UniqueArc<T, A>
```

## Conversion traits

```rust
impl<T: ?Sized, A: Allocator> Borrow<T> for UniqueArc<T, A>
impl<T: ?Sized, A: Allocator> BorrowMut<T> for UniqueArc<T, A>
impl<T: ?Sized, A: Allocator> AsRef<T> for UniqueArc<T, A>
impl<T: ?Sized, A: Allocator> AsMut<T> for UniqueArc<T, A>
impl<T> From<T> for UniqueArc<T>
```

## Comparison, cloning, hashing and marker traits

```rust
impl<T: ?Sized + Sync + Send, A: Allocator + Send + Sync> Send for UniqueArc<T, A>
impl<T: ?Sized + Sync + Send, A: Allocator + Send + Sync> Sync for UniqueArc<T, A>
impl<T: ?Sized, A: Allocator> Unpin for UniqueArc<T, A>
impl<T: ?Sized + PartialEq, A: Allocator> PartialEq for UniqueArc<T, A>
impl<T: ?Sized + PartialOrd, A: Allocator> PartialOrd for UniqueArc<T, A>
impl<T: ?Sized + Ord, A: Allocator> Ord for UniqueArc<T, A>
impl<T: ?Sized + Eq, A: Allocator> Eq for UniqueArc<T, A>
impl<T: ?Sized + Hash, A: Allocator> Hash for UniqueArc<T, A>
```

## Formatting and error traits

```rust
impl<T: ?Sized + Display, A: Allocator> Display for UniqueArc<T, A>
impl<T: ?Sized + Debug, A: Allocator> Debug for UniqueArc<T, A>
impl<T: ?Sized, A: Allocator> Pointer for UniqueArc<T, A>
```

## Other traits

```rust
impl<T: ?Sized, A: Allocator + 'static> PinSafePointer for UniqueArc<T, A>
```

Source: [`sync.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/sync.rs#L4542).
