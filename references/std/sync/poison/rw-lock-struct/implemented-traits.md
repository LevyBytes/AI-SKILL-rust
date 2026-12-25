# Traits implemented by `RwLock`

## Conversion traits

```rust
impl<T> From<T> for RwLock<T>
```

## Comparison, cloning, hashing and marker traits

```rust
impl<T: ?Sized + Send> Send for RwLock<T>
impl<T: ?Sized + Send + Sync> Sync for RwLock<T>
impl<T: Default> Default for RwLock<T>
```

## Formatting and error traits

```rust
impl<T: ?Sized + Debug> Debug for RwLock<T>
```

## Other traits

```rust
impl<T: ?Sized> UnwindSafe for RwLock<T>
impl<T: ?Sized> RefUnwindSafe for RwLock<T>
```

Source: [`rwlock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/rwlock.rs#L94).
