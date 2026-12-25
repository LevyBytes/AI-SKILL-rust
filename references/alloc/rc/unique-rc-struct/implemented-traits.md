# Traits implemented by `UniqueRc`

## Operator traits

```rust
impl<T: ?Sized, A: Allocator> DerefPure for UniqueRc<T, A>
impl<T: ?Sized + Unsize<U>, U: ?Sized, A: Allocator> CoerceUnsized<UniqueRc<U, A>> for UniqueRc<T, A>
impl<T: ?Sized + Unsize<U>, U: ?Sized> DispatchFromDyn<UniqueRc<U>> for UniqueRc<T>
impl<T: ?Sized, A: Allocator> Deref for UniqueRc<T, A>
impl<T: ?Sized, A: Allocator> DerefMut for UniqueRc<T, A>
impl<T: ?Sized, A: Allocator> Drop for UniqueRc<T, A>
```

## Conversion traits

```rust
impl<T: ?Sized, A: Allocator> Borrow<T> for UniqueRc<T, A>
impl<T: ?Sized, A: Allocator> BorrowMut<T> for UniqueRc<T, A>
impl<T: ?Sized, A: Allocator> AsRef<T> for UniqueRc<T, A>
impl<T: ?Sized, A: Allocator> AsMut<T> for UniqueRc<T, A>
impl<T> From<T> for UniqueRc<T>
```

## Comparison, cloning, hashing and marker traits

```rust
impl<T: ?Sized, A: Allocator> !Send for UniqueRc<T, A>
impl<T: ?Sized, A: Allocator> !Sync for UniqueRc<T, A>
impl<T: ?Sized, A: Allocator> Unpin for UniqueRc<T, A>
impl<T: ?Sized + PartialEq, A: Allocator> PartialEq for UniqueRc<T, A>
impl<T: ?Sized + PartialOrd, A: Allocator> PartialOrd for UniqueRc<T, A>
impl<T: ?Sized + Ord, A: Allocator> Ord for UniqueRc<T, A>
impl<T: ?Sized + Eq, A: Allocator> Eq for UniqueRc<T, A>
impl<T: ?Sized + Hash, A: Allocator> Hash for UniqueRc<T, A>
```

## Formatting and error traits

```rust
impl<T: ?Sized + Display, A: Allocator> Display for UniqueRc<T, A>
impl<T: ?Sized + Debug, A: Allocator> Debug for UniqueRc<T, A>
impl<T: ?Sized, A: Allocator> Pointer for UniqueRc<T, A>
```

## Other traits

```rust
impl<T: ?Sized, A: Allocator + 'static> PinSafePointer for UniqueRc<T, A>
```

Source: [`rc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/rc.rs#L4039).
