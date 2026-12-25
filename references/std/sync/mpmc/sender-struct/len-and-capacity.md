# `mpmc::Sender`: `len` and `capacity`

## `len`

```rust
pub fn len(&self) -> usize
```

`impl<T> Sender<T>`. Nightly-only: `mpmc_channel`.

Returns the number of messages in the channel.

### Examples

```rust
#![feature(mpmc_channel)]

use std::sync::mpmc;
use std::thread;

let (send, _recv) = mpmc::channel();
let (tx1, tx2) = (send.clone(), send.clone());

assert_eq!(tx1.len(), 0);

let handle = thread::spawn(move || {
    tx2.send(1u8).unwrap();
});

handle.join().unwrap();

assert_eq!(tx1.len(), 1);
```

## `capacity`

```rust
pub fn capacity(&self) -> Option<usize>
```

`impl<T> Sender<T>`. Nightly-only: `mpmc_channel`.

If the channel is bounded, returns its capacity.

### Examples

```rust
#![feature(mpmc_channel)]

use std::sync::mpmc;
use std::thread;

let (send, _recv) = mpmc::sync_channel(3);
let (tx1, tx2) = (send.clone(), send.clone());

assert_eq!(tx1.capacity(), Some(3));

let handle = thread::spawn(move || {
    tx2.send(1u8).unwrap();
});

handle.join().unwrap();

assert_eq!(tx1.capacity(), Some(3));
```

Source: [`mpmc`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpmc/mod.rs#L570).
