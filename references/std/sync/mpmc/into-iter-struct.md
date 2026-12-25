# `std::sync::mpmc::IntoIter` struct

```rust
pub struct IntoIter<T> { /* private fields */ }
```

`std::sync::mpmc::IntoIter`. Nightly-only: `mpmc_channel`.

An owning iterator over messages on a [`Receiver`](receiver-struct/receiver-struct.md),
created by [`into_iter`](../../../core/iter/into-iterator-trait.md).

This iterator will block whenever [`next`](../../../core/iter/iterator-trait/advancing/next.md)
is called, waiting for a new message, and [`None`](../../../core/option/option-enum/option-enum.md) will be
returned if the corresponding channel has hung up.

## Examples

```rust
#![feature(mpmc_channel)]

use std::sync::mpmc::channel;
use std::thread;

let (send, recv) = channel();

thread::spawn(move || {
    send.send(1u8).unwrap();
    send.send(2u8).unwrap();
    send.send(3u8).unwrap();
});

for x in recv.into_iter() {
    println!("Got: {x}");
}
```

## Trait implementations

```rust
impl<T: Debug> Debug for IntoIter<T>
impl<T> Iterator for IntoIter<T>
```

Source: [`mpmc`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpmc/mod.rs#L852).
