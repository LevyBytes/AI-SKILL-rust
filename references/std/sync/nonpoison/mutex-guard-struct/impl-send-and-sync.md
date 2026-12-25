# `nonpoison::MutexGuard`: `Send` and `Sync`

## `Send` for `MutexGuard<'_, T>`

```rust
impl<T: ?Sized> !Send for MutexGuard<'_, T>
```

Nightly-only: `nonpoison_mutex`.

A [`MutexGuard`](mutex-guard-struct.md) is not `Send` to maximize platform portability.

On platforms that use POSIX threads (commonly referred to as pthreads) there is a requirement to
release mutex locks on the same thread they were acquired.
For this reason, [`MutexGuard`](mutex-guard-struct.md) must not implement `Send` to prevent it being dropped from
another thread.

## `Sync` for `MutexGuard<'_, T>`

```rust
impl<T: ?Sized + Sync> Sync for MutexGuard<'_, T>
```

Nightly-only: `nonpoison_mutex`.

`T` must be `Sync` for a [`MutexGuard<T>`](mutex-guard-struct.md) to be `Sync`
because it is possible to get a `&T` from `&MutexGuard` (via `Deref`).

Source: [`mutex.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/nonpoison/mutex.rs#L110).
