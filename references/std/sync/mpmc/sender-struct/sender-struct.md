# `std::sync::mpmc::Sender` struct

`std::sync::mpmc::Sender`.

```rust
pub struct Sender<T> { /* private fields */ }
```

Nightly-only: `mpmc_channel`.

The sending-half of Rust's synchronous [`channel`](../channel-function.md) type.

Messages can be sent through this channel with [`send`](send.md).

Note: all senders (the original and its clones) need to be dropped for the receiver
to stop blocking to receive messages with [`Receiver::recv`](../receiver-struct/recv.md).

## Examples

```rust
#![feature(mpmc_channel)]

use std::sync::mpmc::channel;
use std::thread;

let (sender, receiver) = channel();
let sender2 = sender.clone();

// First thread owns sender
thread::spawn(move || {
    sender.send(1).unwrap();
});

// Second thread owns sender2
thread::spawn(move || {
    sender2.send(2).unwrap();
});

let msg = receiver.recv().unwrap();
let msg2 = receiver.recv().unwrap();

assert_eq!(3, msg + msg2);
```

## Trait implementations

```rust
impl<T: Send> Send for Sender<T>
impl<T: Send> Sync for Sender<T>
impl<T> UnwindSafe for Sender<T>
impl<T> RefUnwindSafe for Sender<T>
impl<T> Drop for Sender<T>
impl<T> Clone for Sender<T>
impl<T> Debug for Sender<T>
```

Source: [`mpmc`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpmc/mod.rs#L303).
