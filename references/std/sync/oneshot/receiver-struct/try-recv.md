# `oneshot::Receiver`: `try_recv`

```rust
pub fn try_recv(self) -> Result<T, TryRecvError<T>>
```

`impl<T> Receiver<T>`. Nightly-only: `oneshot_channel`.

Attempts to return a pending value on this receiver without blocking.

## Examples

```rust
#![feature(oneshot_channel)]
use std::sync::oneshot;
use std::thread;
use std::time::Duration;

let (sender, mut receiver) = oneshot::channel();

thread::spawn(move || {
    thread::sleep(Duration::from_millis(100));
    sender.send(42).unwrap();
});

// Keep trying until we get the message, doing other work in the process.
loop {
    match receiver.try_recv() {
        Ok(value) => {
            assert_eq!(value, 42);
            break;
        }
        Err(oneshot::TryRecvError::Empty(rx)) => {
            // Retake ownership of the receiver.
            receiver = rx;
#           fn do_other_work() { thread::sleep(Duration::from_millis(25)); }
            do_other_work();
        }
        Err(oneshot::TryRecvError::Disconnected) => panic!("Sender disconnected"),
    }
}
```

Source: [`oneshot.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/oneshot.rs#L250).
