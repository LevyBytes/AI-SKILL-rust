# `mpmc::Sender`: `is_empty` and `is_full`

## `is_empty`

```rust
pub fn is_empty(&self) -> bool
```

`impl<T> Sender<T>`. Nightly-only: `mpmc_channel`.

Returns `true` if the channel is empty.

Note: Zero-capacity channels are always empty.

### Examples

```rust
#![feature(mpmc_channel)]

use std::sync::mpmc;
use std::thread;

let (send, _recv) = mpmc::channel();

let tx1 = send.clone();
let tx2 = send.clone();

assert!(tx1.is_empty());

let handle = thread::spawn(move || {
    tx2.send(1u8).unwrap();
});

handle.join().unwrap();

assert!(!tx1.is_empty());
```

## `is_full`

```rust
pub fn is_full(&self) -> bool
```

`impl<T> Sender<T>`. Nightly-only: `mpmc_channel`.

Returns `true` if the channel is full.

Note: Zero-capacity channels are always full.

### Examples

```rust
#![feature(mpmc_channel)]

use std::sync::mpmc;
use std::thread;

let (send, _recv) = mpmc::sync_channel(1);

let (tx1, tx2) = (send.clone(), send.clone());
assert!(!tx1.is_full());

let handle = thread::spawn(move || {
    tx2.send(1u8).unwrap();
});

handle.join().unwrap();

assert!(tx1.is_full());
```

Source: [`mpmc`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpmc/mod.rs#L504).
