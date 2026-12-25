# `clippy::readonly_write_lock` (perf)

Group: `clippy::perf`. Default level: warn. Added in: 1.73.0.

Message: acquiring a write lock when a read lock would work

## What it does

Looks for calls to `RwLock::write` where the lock is only used for reading.

## Why is this bad?

The write portion of `RwLock` is exclusive, meaning that no other thread
can access the lock while this writer is active.

## Example

```rust,no_run
use std::sync::RwLock;
fn assert_is_zero(lock: &RwLock<i32>) {
    let num = lock.write().unwrap();
    assert_eq!(*num, 0);
}
```

Use instead:

```rust,no_run
use std::sync::RwLock;
fn assert_is_zero(lock: &RwLock<i32>) {
    let num = lock.read().unwrap();
    assert_eq!(*num, 0);
}
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3278).
