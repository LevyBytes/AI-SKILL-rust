# `std::sync::oneshot::Sender` struct

```rust
pub struct Sender<T> { /* private fields */ }
```

`std::sync::oneshot::Sender`. Nightly-only: `oneshot_channel`.

The sending half of a oneshot channel.

## Examples

```rust
#![feature(oneshot_channel)]
use std::sync::oneshot;
use std::thread;

let (sender, receiver) = oneshot::channel();

thread::spawn(move || {
    sender.send("Hello from thread!").unwrap();
});

assert_eq!(receiver.recv().unwrap(), "Hello from thread!");
```

`Sender` cannot be sent between threads if it is sending non-`Send` types.

```rust,compile_fail
#![feature(oneshot_channel)]
use std::sync::oneshot;
use std::thread;
use std::ptr;

let (sender, receiver) = oneshot::channel();

struct NotSend(*mut ());
thread::spawn(move || {
    sender.send(NotSend(ptr::null_mut()));
});

let reply = receiver.try_recv().unwrap();
```

## `send`

```rust
pub fn send(self, t: T) -> Result<(), SendError<T>>
```

`impl<T> Sender<T>`. Nightly-only: `oneshot_channel`.

Attempts to send a value through this channel. This can only fail if the corresponding
[`Receiver<T>`](receiver-struct/receiver-struct.md) has been dropped.

This method is non-blocking (wait-free).

### Examples

```rust
#![feature(oneshot_channel)]
use std::sync::oneshot;
use std::thread;

let (tx, rx) = oneshot::channel();

thread::spawn(move || {
    // Perform some computation.
    let result = 2 + 2;
    tx.send(result).unwrap();
});

assert_eq!(rx.recv().unwrap(), 4);
```

## Trait implementations

```rust
impl<T> Sync for Sender<T>
impl<T> Debug for Sender<T>
```

Source: [`oneshot.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/oneshot.rs#L84).
