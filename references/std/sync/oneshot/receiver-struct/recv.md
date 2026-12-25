# `oneshot::Receiver`: `recv`

```rust
pub fn recv(self) -> Result<T, RecvError>
```

`impl<T> Receiver<T>`. Nightly-only: `oneshot_channel`.

Receives the value from the sending end, blocking the calling thread until it gets it.

Can only fail if the corresponding [`Sender<T>`](../sender-struct.md) has been dropped.

## Examples

```rust
#![feature(oneshot_channel)]
use std::sync::oneshot;
use std::thread;
use std::time::Duration;

let (tx, rx) = oneshot::channel();

thread::spawn(move || {
    thread::sleep(Duration::from_millis(500));
    tx.send("Done!").unwrap();
});

// This will block until the message arrives.
println!("{}", rx.recv().unwrap());
```

Source: [`oneshot.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/oneshot.rs#L209).
