# `PoisonError`: `new`

```rust
pub fn new(data: T) -> PoisonError<T>
```

`impl<T> PoisonError<T>`. Stable since 1.2.0.

Creates a `PoisonError`.

This is generally created by methods like [`Mutex::lock`](../mutex-struct/lock-and-try-lock.md#lock)
or [`RwLock::read`](../rw-lock-struct/read-and-try-read.md#read).

This method may panic if std was built with `panic="abort"`.

Source: [`poison.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison.rs#L269).
