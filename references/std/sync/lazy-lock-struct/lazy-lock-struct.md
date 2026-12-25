# `std::sync::LazyLock` struct

`std::sync::LazyLock`.

```rust
pub struct LazyLock<T, F = fn() -> T> { /* private fields */ }
```

Stable since 1.80.0.

A value which is initialized on the first access.

This type is a thread-safe [`LazyCell`](../../../core/cell/lazy-cell-struct/lazy-cell-struct.md), and can be used in statics.
Since initialization may be called from multiple threads, any
dereferencing call will block the calling thread if another
initialization routine is currently running.

## Poisoning

If the initialization closure passed to [`LazyLock::new`](new-default-and-from.md#new) panics, the lock will be poisoned.
Once the lock is poisoned, any threads that attempt to access this lock (via a dereference
or via an explicit call to [`force()`](force-and-deref.md#force)) will panic.

This concept is similar to that of poisoning in the [`std::sync::poison`](../poison/poison-module.md) module. A key
difference, however, is that poisoning in `LazyLock` is _unrecoverable_. All future accesses of
the lock from other threads will panic, whereas a type in [`std::sync::poison`](../poison/poison-module.md) like
[`std::sync::poison::Mutex`](../poison/mutex-struct/mutex-struct-and-examples.md) allows recovery via [`PoisonError::into_inner()`](../poison/poison-error-struct/into-inner-get-ref-and-get-mut.md#into_inner).

## Examples

Initialize static variables with `LazyLock`.

```rust
use std::sync::LazyLock;

// Note: static items do not call [`Drop`] on program termination, so this won't be deallocated.
// this is fine, as the OS can deallocate the terminated program faster than we can free memory
// but tools like valgrind might report "memory leaks" as it isn't obvious this is intentional.
static DEEP_THOUGHT: LazyLock<String> = LazyLock::new(|| {
# mod another_crate {
#     pub fn great_question() -> String { "42".to_string() }
# }
    // M3 Ultra takes about 16 million years in --release config
    another_crate::great_question()
});

// The `String` is built, stored in the `LazyLock`, and returned as `&String`.
let _ = &*DEEP_THOUGHT;
```

Initialize fields with `LazyLock`.

```rust
use std::sync::LazyLock;

#[derive(Debug)]
struct UseCellLock {
    number: LazyLock<u32>,
}
fn main() {
    let lock: LazyLock<u32> = LazyLock::new(|| 0u32);

    let data = UseCellLock { number: lock };
    println!("{}", *data.number);
}
```

## Trait implementations

```rust
impl<T, F> Drop for LazyLock<T, F>
impl<T, F: FnOnce() -> T> Deref for LazyLock<T, F>
impl<T, F: FnOnce() -> T> DerefMut for LazyLock<T, F>
impl<T: Default> Default for LazyLock<T>
impl<T: Debug, F> Debug for LazyLock<T, F>
impl<T, F> From<T> for LazyLock<T, F>
impl<T: Sync + Send, F: Send> Sync for LazyLock<T, F>
impl<T: RefUnwindSafe + UnwindSafe, F: UnwindSafe> RefUnwindSafe for LazyLock<T, F>
impl<T: UnwindSafe, F: UnwindSafe> UnwindSafe for LazyLock<T, F>
```

Source: [`lazy_lock.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/lazy_lock.rs#L81).
