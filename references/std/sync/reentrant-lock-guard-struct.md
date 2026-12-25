# `std::sync::ReentrantLockGuard` struct

```rust
#[must_use = "if unused the ReentrantLock will immediately unlock"]
pub struct ReentrantLockGuard<'a, T: ?Sized + 'a> { /* private fields */ }
```

`std::sync::ReentrantLockGuard`. Nightly-only: `reentrant_lock`.

An RAII implementation of a "scoped lock" of a re-entrant lock. When this
structure is dropped (falls out of scope), the lock will be unlocked.

The data protected by the mutex can be accessed through this guard via its
[`Deref`](../../core/ops/deref-trait/deref-trait-and-example.md) implementation.

This structure is created by the [`lock`](reentrant-lock-struct/lock.md) method on
[`ReentrantLock`](reentrant-lock-struct/reentrant-lock-struct.md).

## Mutability

Unlike [`MutexGuard`](poison/mutex-guard-struct/mutex-guard-struct.md), `ReentrantLockGuard` does not
implement [`DerefMut`](../../core/ops/deref-trait/deref-mut-trait.md), because implementation of
the trait would violate Rust’s reference aliasing rules. Use interior
mutability (usually [`RefCell`](../../core/cell/ref-cell-struct/ref-cell-struct.md)) in order to mutate
the guarded data.

## Trait implementations

```rust
impl<T: ?Sized> !Send for ReentrantLockGuard<'_, T>
impl<T: ?Sized + Sync> Sync for ReentrantLockGuard<'_, T>
impl<T: ?Sized> Deref for ReentrantLockGuard<'_, T>
impl<T: Debug + ?Sized> Debug for ReentrantLockGuard<'_, T>
impl<T: Display + ?Sized> Display for ReentrantLockGuard<'_, T>
impl<T: ?Sized> Drop for ReentrantLockGuard<'_, T>
```

Source: [`reentrant_lock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/reentrant_lock.rs#L207).
