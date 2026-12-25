# `alloc::task`: making a waker from a closure with `waker_fn` and `local_waker_fn`

## `waker_fn`

```rust
pub fn waker_fn<F: Fn() + Send + Sync + 'static>(f: F) -> Waker
```

`std::task::waker_fn`, also `alloc::task::waker_fn`. Nightly-only: `waker_fn`.

Converts a closure into a [`Waker`](../../core/task/waker-struct/waker-struct.md).

The closure gets called every time the waker is woken.

### Examples

```rust
#![feature(waker_fn)]
use std::task::waker_fn;

let waker = waker_fn(|| println!("woken"));

waker.wake_by_ref(); // Prints "woken".
waker.wake();        // Prints "woken".
```

## `local_waker_fn`

```rust
pub fn local_waker_fn<F: Fn() + Send + Sync + 'static>(f: F) -> LocalWaker
```

`std::task::local_waker_fn`, also `alloc::task::local_waker_fn`. Nightly-only: `waker_fn`.

Converts a closure into a [`LocalWaker`](../../core/task/local-waker-struct/local-waker-struct.md).

The closure gets called every time the local waker is woken.

### Examples

```rust
#![feature(local_waker)]
#![feature(waker_fn)]
use std::task::local_waker_fn;

let waker = local_waker_fn(|| println!("woken"));

waker.wake_by_ref(); // Prints "woken".
waker.wake();        // Prints "woken".
```

Source: [`task.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/task.rs#L152).
