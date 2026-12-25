# `clippy::mutex_atomic` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: pre 1.29.0.

Message: using a mutex where an atomic value could be used instead.

## What it does

Checks for usage of `Mutex<X>` where an atomic will do.

## Why restrict this?

Using a mutex just to make access to a plain bool or
reference sequential is shooting flies with cannons.
`std::sync::atomic::AtomicBool` and `std::sync::atomic::AtomicPtr` are leaner and
faster.

On the other hand, `Mutex`es are, in general, easier to
verify correctness. An atomic does not behave the same as
an equivalent mutex. See [this issue](https://github.com/rust-lang/rust-clippy/issues/4295)'s
commentary for more details.

## Known problems

* This lint cannot detect if the mutex is actually used
  for waiting before a critical section.
* This lint has a false positive that warns without considering the case
  where `Mutex` is used together with `Condvar`.

## Example

```rust,no_run
# let y = true;
# use std::sync::Mutex;
let x = Mutex::new(&y);
```

Use instead:

```rust,no_run
# let y = true;
# use std::sync::atomic::AtomicBool;
let x = AtomicBool::new(y);
```

Source: [`mutex_atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/mutex_atomic.rs#L13).
