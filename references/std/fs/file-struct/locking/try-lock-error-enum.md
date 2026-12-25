# `std::fs::TryLockError` enum

```rust
pub enum TryLockError {
    Error(Error),
    WouldBlock,
}
```

`std::fs::TryLockError`. Stable since 1.89.0.

An enumeration of possible errors which can occur while trying to acquire a lock
from the [`try_lock`](try-lock.md) method and [`try_lock_shared`](try-lock-shared.md) method on a [`File`](../file-struct.md).

## Variants

- **`Error`**: The lock could not be acquired due to an I/O error on the file. The standard library will
  not return an [`ErrorKind::WouldBlock`](../../../../core/io/error-kind-enum/error-kind-enum.md) error inside `TryLockError::Error`
- **`WouldBlock`**: The lock could not be acquired at this time because it is held by another handle/process.

## Trait implementations

```rust
impl Error for TryLockError
impl Debug for TryLockError
impl Display for TryLockError
impl From<TryLockError> for Error
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L145).
