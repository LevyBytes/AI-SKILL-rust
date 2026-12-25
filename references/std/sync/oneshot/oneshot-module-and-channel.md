# `std::sync::oneshot` module and its `channel` function

Module `std::sync::oneshot`. Nightly-only: `oneshot_channel`.

A single-producer, single-consumer (oneshot) channel.

This is an experimental module, so the API will likely change.

## `channel`

```rust
#[must_use]
pub fn channel<T>() -> (Sender<T>, Receiver<T>)
```

`std::sync::oneshot::channel`. Nightly-only: `oneshot_channel`.

Creates a new oneshot channel, returning the sender/receiver halves.

### Examples

```rust
#![feature(oneshot_channel)]
use std::sync::oneshot;
use std::thread;

let (sender, receiver) = oneshot::channel();

// Spawn off an expensive computation.
thread::spawn(move || {
#   fn expensive_computation() -> i32 { 42 }
    sender.send(expensive_computation()).unwrap();
    // `sender` is consumed by `send`, so we cannot use it anymore.
});

# fn do_other_work() -> i32 { 42 }
do_other_work();

// Let's see what that answer was...
println!("{:?}", receiver.recv().unwrap());
// `receiver` is consumed by `recv`, so we cannot use it anymore.
```

Source: [`oneshot.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/oneshot.rs).
