# `mpmc::Receiver`: `len` and `capacity`

## `len`

```rust
pub fn len(&self) -> usize
```

`impl<T> Receiver<T>`. Nightly-only: `mpmc_channel`.

Returns the number of messages in the channel.

### Examples

```rust
#![feature(mpmc_channel)]

use std::sync::mpmc;
use std::thread;

let (send, recv) = mpmc::channel();

assert_eq!(recv.len(), 0);

let handle = thread::spawn(move || {
    send.send(1u8).unwrap();
});

handle.join().unwrap();

assert_eq!(recv.len(), 1);
```

## `capacity`

```rust
pub fn capacity(&self) -> Option<usize>
```

`impl<T> Receiver<T>`. Nightly-only: `mpmc_channel`.

If the channel is bounded, returns its capacity.

### Examples

```rust
#![feature(mpmc_channel)]

use std::sync::mpmc;
use std::thread;

let (send, recv) = mpmc::sync_channel(3);

assert_eq!(recv.capacity(), Some(3));

let handle = thread::spawn(move || {
    send.send(1u8).unwrap();
});

handle.join().unwrap();

assert_eq!(recv.capacity(), Some(3));
```

Source: [`mpmc`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpmc/mod.rs#L1299).
