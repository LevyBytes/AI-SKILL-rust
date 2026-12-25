# `std::sync::Mutex`: poisoning

## Poisoning

The mutexes in this module implement a strategy called "poisoning" where a
mutex becomes poisoned if it recognizes that the thread holding it has
panicked.

Once a mutex is poisoned, all other threads are unable to access the data by
default as it is likely tainted (some invariant is not being upheld). For a
mutex, this means that the [`lock`](lock-and-try-lock.md#lock) and [`try_lock`](lock-and-try-lock.md#try_lock) methods return a
[`Result`](../../../../core/result/result-enum/result-enum.md) which indicates whether a mutex has been poisoned or not. Most
usage of a mutex will simply [`unwrap()`](../../../../core/result/result-enum/unwrap.md) these results, propagating panics
among threads to ensure that a possibly invalid invariant is not witnessed.

Poisoning is only advisory: the [`PoisonError`](../poison-error-struct/poison-error-struct.md) type has an [`into_inner`](../poison-error-struct/into-inner-get-ref-and-get-mut.md#into_inner)
method which will return the guard that would have otherwise been returned
on a successful lock. This allows access to the data, despite the lock being
poisoned.

In addition, the panic detection is not ideal, so even unpoisoned mutexes
need to be handled with care, since certain panics may have been skipped.
Here is a non-exhaustive list of situations where this might occur:

- If a mutex is locked while a panic is underway, e.g. within a [`Drop`](../../../../core/ops/drop-trait/drop-trait.md)
  implementation or a [panic hook](../../../panic/set-hook-and-take-hook.md#set_hook), panicking for the second time while the
  lock is held will leave the mutex unpoisoned. Note that while double panic
  usually aborts the program, [`catch_unwind`](../../../panic/catch-unwind-function.md) can prevent this.

- Locking and unlocking the mutex across different panic contexts, e.g. by
  storing the guard to a [`Cell`](../../../../core/cell/cell-struct/cell-struct.md) within [`Drop::drop`](../../../../core/ops/drop-trait/drop-method-and-explicit-calls.md) and accessing it
  outside, or vice versa, can affect poisoning status in an unexpected way.

- Foreign exceptions do not currently trigger poisoning even in absence of
  other panics.

While this rarely happens in realistic code, `unsafe` code cannot rely on
poisoning for soundness, since the behavior of poisoning can depend on
outside context. Here's an example of **incorrect** use of poisoning:

```rust
use std::sync::Mutex;

struct MutexBox<T> {
    data: Mutex<*mut T>,
}

impl<T> MutexBox<T> {
    pub fn new(value: T) -> Self {
        Self {
            data: Mutex::new(Box::into_raw(Box::new(value))),
        }
    }

    pub fn replace_with(&self, f: impl FnOnce(T) -> T) {
        let ptr = self.data.lock().expect("`Mutex` should not be poisoned");
        // While `f` is running, the data is moved out of `*ptr`. If `f`
        // panics, `*ptr` keeps pointing at a dropped value. The intention
        // is that this will poison the mutex, so the following calls to
        // `replace_with` will panic without reading `*ptr`. But since
        // poisoning is not guaranteed to occur if this is run from a panic
        // hook, this can lead to use-after-free.
        unsafe {
            (*ptr).write(f((*ptr).read()));
        }
    }
}
```

Source: [`mutex.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/poison/mutex.rs#L227).
