# `LockResult`, `TryLockResult` and `TryLockError`

## `TryLockError` enum

```rust
pub enum TryLockError<T> {
    Poisoned(PoisonError<T>),
    WouldBlock,
}
```

`std::sync::poison::TryLockError`, also `std::sync::TryLockError`. Stable since 1.0.0.

An enumeration of possible errors associated with a `TryLockResult` which
can occur while trying to acquire a lock, from the [`try_lock`](mutex-struct/lock-and-try-lock.md#try_lock) method on a
[`Mutex`](mutex-struct/mutex-struct-and-examples.md) or the [`try_read`](rw-lock-struct/read-and-try-read.md#try_read) and [`try_write`](rw-lock-struct/write-and-try-write.md#try_write) methods on an [`RwLock`](rw-lock-struct/rw-lock-struct.md).

### Variants

- **`Poisoned`**: The lock could not be acquired because another thread failed while holding
  the lock.
- **`WouldBlock`**: The lock could not be acquired at this time because the operation would
  otherwise block.

### Trait implementations

```rust
impl<T> From<PoisonError<T>> for TryLockError<T>
impl<T> Debug for TryLockError<T>
impl<T> Display for TryLockError<T>
impl<T> Error for TryLockError<T>
```

## `LockResult` type alias

```rust
pub type LockResult<T> = Result<T, PoisonError<T>>;
```

`std::sync::poison::LockResult`, also `std::sync::LockResult`. Stable since 1.0.0.

A type alias for the result of a lock method which can be poisoned.

The [`Ok`](../../../core/result/result-enum/result-enum.md) variant of this result indicates that the primitive was not
poisoned, and the operation result is contained within. The [`Err`](../../../core/result/result-enum/result-enum.md) variant indicates
that the primitive was poisoned. Note that the [`Err`](../../../core/result/result-enum/result-enum.md) variant *also* carries
an associated value assigned by the lock method, and it can be acquired through the
[`into_inner`](poison-error-struct/into-inner-get-ref-and-get-mut.md#into_inner) method. The semantics of the associated value depends on the corresponding
lock method.

## `TryLockResult` type alias

```rust
pub type TryLockResult<Guard> = Result<Guard, TryLockError<Guard>>;
```

`std::sync::poison::TryLockResult`, also `std::sync::TryLockResult`. Stable since 1.0.0.

A type alias for the result of a nonblocking locking method.

For more information, see `LockResult`. A `TryLockResult` doesn't
necessarily hold the associated guard in the [`Err`](../../../core/result/result-enum/result-enum.md) type as the lock might not
have been acquired for other reasons.

Source: [`poison.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison.rs#L210).
