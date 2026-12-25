# `std::sync::oneshot::Receiver` struct

`std::sync::oneshot::Receiver`.

```rust
pub struct Receiver<T> { /* private fields */ }
```

Nightly-only: `oneshot_channel`.

The receiving half of a oneshot channel.

## Examples

```rust
#![feature(oneshot_channel)]
use std::sync::oneshot;
use std::thread;
use std::time::Duration;

let (sender, receiver) = oneshot::channel();

thread::spawn(move || {
    thread::sleep(Duration::from_millis(100));
    sender.send("Hello after delay!").unwrap();
});

println!("Waiting for message...");
println!("{}", receiver.recv().unwrap());
```

`Receiver` cannot be sent between threads if it is receiving non-`Send` types.

```rust,compile_fail
# #![feature(oneshot_channel)]
# use std::sync::oneshot;
# use std::thread;
# use std::ptr;
#
let (sender, receiver) = oneshot::channel();

struct NotSend(*mut ());
sender.send(NotSend(ptr::null_mut()));

thread::spawn(move || {
    let reply = receiver.try_recv().unwrap();
});
```

## Trait implementations

```rust
impl<T> Sync for Receiver<T>
impl<T> Debug for Receiver<T>
```

Source: [`oneshot.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/oneshot.rs#L174).
