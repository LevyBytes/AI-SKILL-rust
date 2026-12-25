# `mpmc::Receiver`: `is_empty` and `is_full`

## `is_empty`

```rust
pub fn is_empty(&self) -> bool
```

`impl<T> Receiver<T>`. Nightly-only: `mpmc_channel`.

Returns `true` if the channel is empty.

Note: Zero-capacity channels are always empty.

### Examples

```rust
#![feature(mpmc_channel)]

use std::sync::mpmc;
use std::thread;

let (send, recv) = mpmc::channel();

assert!(recv.is_empty());

let handle = thread::spawn(move || {
    send.send(1u8).unwrap();
});

handle.join().unwrap();

assert!(!recv.is_empty());
```

## `is_full`

```rust
pub fn is_full(&self) -> bool
```

`impl<T> Receiver<T>`. Nightly-only: `mpmc_channel`.

Returns `true` if the channel is full.

Note: Zero-capacity channels are always full.

### Examples

```rust
#![feature(mpmc_channel)]

use std::sync::mpmc;
use std::thread;

let (send, recv) = mpmc::sync_channel(1);

assert!(!recv.is_full());

let handle = thread::spawn(move || {
    send.send(1u8).unwrap();
});

handle.join().unwrap();

assert!(recv.is_full());
```

Source: [`mpmc`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpmc/mod.rs#L1235).
