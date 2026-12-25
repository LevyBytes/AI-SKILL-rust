# `std::sync::OnceLock` struct

`std::sync::OnceLock`.

```rust
pub struct OnceLock<T> { /* private fields */ }
```

Stable since 1.70.0.

A synchronization primitive which can nominally be written to only once.

This type is a thread-safe [`OnceCell`](../../../core/cell/once-cell-struct/once-cell-struct.md), and can be used in statics.
In many simple cases, you can use [`LazyLock<T, F>`](../lazy-lock-struct/lazy-lock-struct.md) instead to get the benefits of this type
with less effort: `LazyLock<T, F>` "looks like" `&T` because it initializes with `F` on deref!
Where OnceLock shines is when LazyLock is too simple to support a given case, as LazyLock
doesn't allow additional inputs to its function after you call [`LazyLock::new(|| ...)`](../lazy-lock-struct/new-default-and-from.md#new).

A `OnceLock` can be thought of as a safe abstraction over uninitialized data that becomes
initialized once written.

Unlike [`Mutex`](../poison/mutex-struct/mutex-struct-and-examples.md), `OnceLock` is never poisoned on panic.

## Examples

Writing to a `OnceLock` from a separate thread:

```rust
use std::sync::OnceLock;

static CELL: OnceLock<usize> = OnceLock::new();

// `OnceLock` has not been written to yet.
assert!(CELL.get().is_none());

// Spawn a thread and write to `OnceLock`.
std::thread::spawn(|| {
    let value = CELL.get_or_init(|| 12345);
    assert_eq!(value, &12345);
})
.join()
.unwrap();

// `OnceLock` now contains the value.
assert_eq!(
    CELL.get(),
    Some(&12345),
);
```

You can use `OnceLock` to implement a type that requires "append-only" logic:

The full example is in [once-lock-struct-example.rs](../../../../assets/std/once-lock-struct-example.rs), 51 lines.

## Trait implementations

```rust
impl<T: Sync + Send> Sync for OnceLock<T>
impl<T: Send> Send for OnceLock<T>
impl<T: RefUnwindSafe + UnwindSafe> RefUnwindSafe for OnceLock<T>
impl<T: UnwindSafe> UnwindSafe for OnceLock<T>
impl<T> Default for OnceLock<T>
impl<T: Debug> Debug for OnceLock<T>
impl<T: Clone> Clone for OnceLock<T>
impl<T> From<T> for OnceLock<T>
impl<T: PartialEq> PartialEq for OnceLock<T>
impl<T: Eq> Eq for OnceLock<T>
impl<T> Drop for OnceLock<T>
```

Source: [`once_lock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/once_lock.rs#L109).
