# `mpmc::Receiver`: `iter` and `try_iter`

## `iter`

```rust
pub fn iter(&self) -> Iter<'_, T>
```

`impl<T> Receiver<T>`. Nightly-only: `mpmc_channel`.

Returns an iterator that will block waiting for messages, but never
[`panic!`](../../../macros/panic-macro.md). It will return [`None`](../../../../core/option/option-enum/option-enum.md) when the channel has hung up.

### Examples

```rust
#![feature(mpmc_channel)]

use std::sync::mpmc::channel;
use std::thread;

let (send, recv) = channel();

thread::spawn(move || {
    send.send(1).unwrap();
    send.send(2).unwrap();
    send.send(3).unwrap();
});

let mut iter = recv.iter();
assert_eq!(iter.next(), Some(1));
assert_eq!(iter.next(), Some(2));
assert_eq!(iter.next(), Some(3));
assert_eq!(iter.next(), None);
```

## `try_iter`

```rust
pub fn try_iter(&self) -> TryIter<'_, T>
```

`impl<T> Receiver<T>`. Nightly-only: `mpmc_channel`.

Returns an iterator that will attempt to yield all pending values.
It will return `None` if there are no more pending values or if the
channel has hung up. The iterator will never [`panic!`](../../../macros/panic-macro.md) or block the
user by waiting for values.

### Examples

```rust,no_run
#![feature(mpmc_channel)]

use std::sync::mpmc::channel;
use std::thread;
use std::time::Duration;

let (sender, receiver) = channel();

// nothing is in the buffer yet
assert!(receiver.try_iter().next().is_none());

thread::spawn(move || {
    thread::sleep(Duration::from_secs(1));
    sender.send(1).unwrap();
    sender.send(2).unwrap();
    sender.send(3).unwrap();
});

// nothing is in the buffer yet
assert!(receiver.try_iter().next().is_none());

// block for two seconds
thread::sleep(Duration::from_secs(2));

let mut iter = receiver.try_iter();
assert_eq!(iter.next(), Some(1));
assert_eq!(iter.next(), Some(2));
assert_eq!(iter.next(), Some(3));
assert_eq!(iter.next(), None);
```

Source: [`mpmc`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpmc/mod.rs#L1389).
