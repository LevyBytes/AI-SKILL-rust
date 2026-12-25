# Traits implemented by `pointer`: coercion, comparison, marker and formatting

## Operator traits

```rust
impl<'a, T: PointeeSized + Unsize<U>, U: PointeeSized> CoerceUnsized<*mut U> for &'a mut T
impl<'a, T: PointeeSized + Unsize<U>, U: PointeeSized> CoerceUnsized<*const U> for &'a mut T
impl<'a, T: PointeeSized + Unsize<U>, U: PointeeSized> CoerceUnsized<*const U> for &'a T
impl<T: PointeeSized + Unsize<U>, U: PointeeSized> CoerceUnsized<*mut U> for *mut T
impl<T: PointeeSized + Unsize<U>, U: PointeeSized> CoerceUnsized<*const U> for *mut T
impl<T: PointeeSized + Unsize<U>, U: PointeeSized> CoerceUnsized<*const U> for *const T
impl<T: PointeeSized + Unsize<U>, U: PointeeSized> DispatchFromDyn<*const U> for *const T
impl<T: PointeeSized + Unsize<U>, U: PointeeSized> DispatchFromDyn<*mut U> for *mut T
```

## Conversion traits

```rust
impl<T> From<*mut T> for AtomicPtr<T>
```

## Comparison, cloning, hashing and marker traits

```rust
impl<T: PointeeSized> PartialEq for *const T
impl<T: PointeeSized> Eq for *const T
impl<T: PointeeSized> Ord for *const T
impl<T: PointeeSized> PartialOrd for *const T
impl<T: ?Sized + Thin> Default for *const T
impl<T: PointeeSized> PartialEq for *mut T
impl<T: PointeeSized> Eq for *mut T
impl<T: PointeeSized> Ord for *mut T
impl<T: PointeeSized> PartialOrd for *mut T
impl<T: ?Sized + Thin> Default for *mut T
impl<T: PointeeSized> Clone for *const T
impl<T: PointeeSized> Clone for *mut T
impl<T: PointeeSized> !Send for *const T
impl<T: PointeeSized> !Send for *mut T
impl<T: PointeeSized> Copy for *const T
impl<T: PointeeSized> Copy for *mut T
impl<T: PointeeSized> !Sync for *const T
impl<T: PointeeSized> !Sync for *mut T
impl<T: PointeeSized> Freeze for *const T
impl<T: PointeeSized> Freeze for *mut T
impl<T: PointeeSized> UnsafeUnpin for *const T
impl<T: PointeeSized> UnsafeUnpin for *mut T
impl<T: PointeeSized> Unpin for *const T
impl<T: PointeeSized> Unpin for *mut T
impl<T: ?Sized + PointeeSized> Hash for *const T
impl<T: ?Sized + PointeeSized> Hash for *mut T
```

## Formatting and error traits

```rust
impl<T: PointeeSized> Pointer for *const T
impl<T: PointeeSized> Pointer for *mut T
impl<T: PointeeSized> Debug for *const T
impl<T: PointeeSized> Debug for *mut T
```

## Other traits

```rust
impl<T> VaArgSafe for *mut T
impl<T> VaArgSafe for *const T
impl<T: RefUnwindSafe + PointeeSized> UnwindSafe for *const T
impl<T: RefUnwindSafe + PointeeSized> UnwindSafe for *mut T
impl<T> AtomicPrimitive for *mut T
impl<T> SimdElement for *const T where T: Pointee<Metadata = ()>
impl<T> SimdElement for *mut T where T: Pointee<Metadata = ()>
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L590).
