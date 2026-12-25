# `nonpoison::Mutex`: `with_mut`

```rust
pub fn with_mut<F, R>(&self, f: F) -> R
where
    F: FnOnce(&mut T) -> R,
```

`impl<T: ?Sized> Mutex<T>`. Nightly-only: `lock_value_accessors`.

Acquires the mutex and provides mutable access to the underlying data by passing
a mutable reference to the given closure.

This method acquires the lock, calls the provided closure with a mutable reference
to the data, and returns the result of the closure. The lock is released after
the closure completes, even if it panics.

## Examples

```rust
#![feature(lock_value_accessors, nonpoison_mutex)]

use std::sync::nonpoison::Mutex;

let mutex = Mutex::new(2);

let result = mutex.with_mut(|data| {
    *data += 3;

    *data + 5
});

assert_eq!(*mutex.lock(), 5);
assert_eq!(result, 10);
```

Source: [`mutex.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/nonpoison/mutex.rs#L407).
