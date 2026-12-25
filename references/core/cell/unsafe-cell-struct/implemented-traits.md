# Traits implemented by `UnsafeCell`

## Operator traits

```rust
impl<T: CoerceUnsized<U>, U> CoerceUnsized<UnsafeCell<U>> for UnsafeCell<T>
impl<T: DispatchFromDyn<U>, U> DispatchFromDyn<UnsafeCell<U>> for UnsafeCell<T>
```

## Conversion traits

```rust
impl<T> From<T> for UnsafeCell<T>
```

## Comparison, cloning, hashing and marker traits

```rust
impl<T: PointeeSized> !Freeze for UnsafeCell<T>
impl<T: ?Sized> !Sync for UnsafeCell<T>
impl<T: Default> Default for UnsafeCell<T>
```

## Formatting and error traits

```rust
impl<T: ?Sized> Debug for UnsafeCell<T>
```

## Other traits

```rust
impl<T: ?Sized> !RefUnwindSafe for UnsafeCell<T>
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L2311).
