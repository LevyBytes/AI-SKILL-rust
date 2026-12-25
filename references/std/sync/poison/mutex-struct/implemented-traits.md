# Traits implemented by `Mutex`

## Conversion traits

```rust
impl<T> From<T> for Mutex<T>
```

## Comparison, cloning, hashing and marker traits

```rust
impl<T: ?Sized + Send> Send for Mutex<T>
impl<T: ?Sized + Send> Sync for Mutex<T>
impl<T: Default> Default for Mutex<T>
```

## Formatting and error traits

```rust
impl<T: ?Sized + Debug> Debug for Mutex<T>
```

## Other traits

```rust
impl<T: ?Sized> UnwindSafe for Mutex<T>
impl<T: ?Sized> RefUnwindSafe for Mutex<T>
```

Source: [`mutex.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/mutex.rs#L227).
