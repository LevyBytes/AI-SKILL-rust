# `std::sync::mpmc::Iter` struct

```rust
pub struct Iter<'a, T: 'a> { /* private fields */ }
```

`std::sync::mpmc::Iter`. Nightly-only: `mpmc_channel`.

An iterator over messages on a [`Receiver`](receiver-struct/receiver-struct.md), created by [`iter`](receiver-struct/iter-and-try-iter.md#iter).

This iterator will block whenever [`next`](../../../core/iter/iterator-trait/advancing/next.md) is called,
waiting for a new message, and [`None`](../../../core/option/option-enum/option-enum.md) will be returned
when the corresponding channel has hung up.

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

for x in recv.iter() {
    println!("Got: {x}");
}
```

## Trait implementations

```rust
impl<'a, T: Debug + 'a> Debug for Iter<'a, T>
impl<'a, T> Iterator for Iter<'a, T>
```

Source: [`mpmc`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpmc/mod.rs#L769).
