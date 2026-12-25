# Traits implemented by `PhantomData`

## Comparison, cloning, hashing and marker traits

```rust
impl<T: PointeeSized> Hash for PhantomData<T>
impl<T: PointeeSized> PartialEq for PhantomData<T>
impl<T: PointeeSized> Eq for PhantomData<T>
impl<T: PointeeSized> PartialOrd for PhantomData<T>
impl<T: PointeeSized> Ord for PhantomData<T>
impl<T: PointeeSized> Copy for PhantomData<T>
impl<T: PointeeSized> Clone for PhantomData<T>
impl<T: PointeeSized> Default for PhantomData<T>
impl<T: PointeeSized> StructuralPartialEq for PhantomData<T>
impl<T: PointeeSized> Freeze for PhantomData<T>
impl<T: PointeeSized> UnsafeUnpin for PhantomData<T>
```

## Formatting and error traits

```rust
impl<T: ?Sized> Debug for PhantomData<T>
```

## Other traits

```rust
impl<T: ?Sized> CloneFromCell for PhantomData<T>
```

Source: [`marker.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/marker.rs#L811).
