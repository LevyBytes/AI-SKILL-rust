# `clippy::mutex_integer` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: pre 1.29.0.

Message: using a mutex for an integer type

## What it does

Checks for usage of `Mutex<X>` where `X` is an integral
type.

## Why restrict this?

Using a mutex just to make access to a plain integer
sequential is
shooting flies with cannons. `std::sync::atomic::AtomicUsize` is leaner and faster.

On the other hand, `Mutex`es are, in general, easier to
verify correctness. An atomic does not behave the same as
an equivalent mutex. See [this issue](https://github.com/rust-lang/rust-clippy/issues/4295)'s
commentary for more details.

## Known problems

* This lint cannot detect if the mutex is actually used
  for waiting before a critical section.
* This lint has a false positive that warns without considering the case
  where `Mutex` is used together with `Condvar`.
* This lint suggest using `AtomicU64` instead of `Mutex<u64>`, but
  `AtomicU64` is not available on some 32-bit platforms.

## Example

```rust,no_run
# use std::sync::Mutex;
let x = Mutex::new(0usize);
```

Use instead:

```rust,no_run
# use std::sync::atomic::AtomicUsize;
let x = AtomicUsize::new(0usize);
```

Source: [`mutex_atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/mutex_atomic.rs#L53).
