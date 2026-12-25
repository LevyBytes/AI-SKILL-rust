# `std::sync::mpsc::IntoIter` struct

```rust
pub struct IntoIter<T> { /* private fields */ }
```

`std::sync::mpsc::IntoIter`. Stable since 1.1.0.

An owning iterator over messages on a [`Receiver`](receiver-struct/receiver-struct.md),
created by [`into_iter`](../../../core/iter/into-iterator-trait.md).

This iterator will block whenever [`next`](../../../core/iter/iterator-trait/advancing/next.md)
is called, waiting for a new message, and [`None`](../../../core/option/option-enum/option-enum.md) will be
returned if the corresponding channel has hung up.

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

for x in recv.into_iter() {
    println!("Got: {x}");
}
```

## Trait implementations

```rust
impl<T: Debug> Debug for IntoIter<T>
impl<T> Iterator for IntoIter<T>
```

Source: [`mpsc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpsc.rs#L301).
