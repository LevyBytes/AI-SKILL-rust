# Traits implemented by `NonNull`

## Operator traits

```rust
impl<T, U: PointeeSized> CoerceUnsized<NonNull<U>> for NonNull<T> where T: Unsize<U> + PointeeSized
impl<T, U: PointeeSized> DispatchFromDyn<NonNull<U>> for NonNull<T> where T: Unsize<U> + PointeeSized
```

## Conversion traits

```rust
impl<T: PointeeSized> From<&mut T> for NonNull<T>
impl<T: PointeeSized> From<&T> for NonNull<T>
```

## Comparison, cloning, hashing and marker traits

```rust
impl<T: PointeeSized> !Send for NonNull<T>
impl<T: PointeeSized> !Sync for NonNull<T>
impl<T: PointeeSized> Clone for NonNull<T>
impl<T: PointeeSized> Copy for NonNull<T>
impl<T: PointeeSized> Eq for NonNull<T>
impl<T: PointeeSized> PartialEq for NonNull<T>
impl<T: PointeeSized> Ord for NonNull<T>
impl<T: PointeeSized> PartialOrd for NonNull<T>
impl<T: PointeeSized> Hash for NonNull<T>
```

## Formatting and error traits

```rust
impl<T: PointeeSized> Debug for NonNull<T>
impl<T: PointeeSized> Pointer for NonNull<T>
```

## Other traits

```rust
impl<T: RefUnwindSafe + PointeeSized> UnwindSafe for NonNull<T>
```

Source: [`non_null.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ptr/non_null.rs#L79).
