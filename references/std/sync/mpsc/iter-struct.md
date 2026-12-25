# `std::sync::mpsc::Iter` struct

```rust
pub struct Iter<'a, T: 'a> { /* private fields */ }
```

`std::sync::mpsc::Iter`. Stable since 1.0.0.

An iterator over messages on a [`Receiver`](receiver-struct/receiver-struct.md), created by [`iter`](receiver-struct/iter-and-try-iter.md#iter).

This iterator will block whenever [`next`](../../../core/iter/iterator-trait/advancing/next.md) is called,
waiting for a new message, and [`None`](../../../core/option/option-enum/option-enum.md) will be returned
when the corresponding channel has hung up.

## Examples

```rust
use std::sync::mpsc::channel;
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

Source: [`mpsc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpsc.rs#L222).
