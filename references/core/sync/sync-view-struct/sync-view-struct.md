# `std::sync::SyncView`: why it is always `Sync`, with examples

`std::sync::SyncView`, also `core::sync::SyncView`.

```rust
#[repr(transparent)]
pub struct SyncView<T: ?Sized> { /* private fields */ }
```

Nightly-only: `exclusive_wrapper`.

`SyncView` provides _mutable_ access, also referred to as _exclusive_
access to the underlying value. However, it only permits _immutable_, or _shared_
access to the underlying value when that value is [`Sync`](../../marker/sync-trait.md).

While this may seem not very useful, it allows `SyncView` to _unconditionally_
implement `Sync`. Indeed, the safety requirements of `Sync` state that for `SyncView`
to be `Sync`, it must be sound to _share_ across threads, that is, it must be sound
for `&SyncView` to cross thread boundaries. By design, a `&SyncView<T>` for non-`Sync`
`T` has no API whatsoever, making it useless, thus harmless, thus memory safe.

Certain constructs like [`Future`](../../future/future-trait.md)s can only be used with _exclusive_ access,
and are often [`Send`](../../marker/send-trait.md) but not `Sync`, so `SyncView` can be used as hint to the
Rust compiler that something is `Sync` in practice.

## Examples

A non-`Sync` field prevents the wrapping struct from being `Sync`:

```rust,compile_fail,E0277
use std::sync::mpsc::{self, Receiver};

struct Inbox {
    name: &'static str,
    receiver: Receiver<u32>,
}

fn require_send<T: Send>() {}
fn require_send_sync<T: Send + Sync>() {}

require_send::<Inbox>();      // compiled
require_send_sync::<Inbox>(); // compile-failed
```

`SyncView` makes the value `Sync` without stripping the struct of its
functionality:

```rust,ignore-wasm
#![feature(exclusive_wrapper)]

use std::sync::SyncView;
use std::sync::mpsc::{self, Receiver};
use std::thread;

struct Inbox {
    name: &'static str,
    receiver: SyncView<Receiver<u32>>,
}

impl Inbox {
    fn name(&self) -> &'static str {
        self.name
    }

    fn recv(&mut self) -> u32 {
        self.receiver.as_mut().recv().unwrap()
    }
}

let (sender, receiver) = mpsc::channel();
let mut inbox = Inbox { name: "jobs", receiver: SyncView::new(receiver) };
sender.send(42).unwrap();
drop(sender);

thread::scope(|scope| {
    let reader = scope.spawn(|| inbox.name());
    assert_eq!(inbox.name(), "jobs");
    assert_eq!(reader.join().unwrap(), "jobs");
});

let message = thread::spawn(move || inbox.recv()).join().unwrap();
assert_eq!(message, 42);
println!("Shared Inbox across threads, then moved it to a worker and received 42");
```

## Parallels with a mutex

In some sense, `SyncView` can be thought of as a _compile-time_ version of
a mutex, as the borrow-checker guarantees that only one `&mut` can exist
for any value. This is a parallel with the fact that
`&` and `&mut` references together can be thought of as a _compile-time_
version of a read-write lock.

Source: [`sync_view.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/sync_view.rs#L103).
