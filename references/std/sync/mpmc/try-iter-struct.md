# `std::sync::mpmc::TryIter` struct

```rust
pub struct TryIter<'a, T: 'a> { /* private fields */ }
```

`std::sync::mpmc::TryIter`. Nightly-only: `mpmc_channel`.

An iterator that attempts to yield all pending values for a [`Receiver`](receiver-struct/receiver-struct.md),
created by [`try_iter`](receiver-struct/iter-and-try-iter.md#try_iter).

[`None`](../../../core/option/option-enum/option-enum.md) will be returned when there are no pending values remaining or
if the corresponding channel has hung up.

This iterator will never block the caller in order to wait for data to
become available. Instead, it will return [`None`](../../../core/option/option-enum/option-enum.md). (See [`std::sync`](../blocking-guarantees.md#blocking-guarantees) for
precise guarantees on blocking.)

## Examples

```rust
#![feature(mpmc_channel)]

use std::sync::mpmc::channel;
use std::thread;
use std::time::Duration;

let (sender, receiver) = channel();

// Nothing is in the buffer yet
assert!(receiver.try_iter().next().is_none());
println!("Nothing in the buffer...");

thread::spawn(move || {
    sender.send(1).unwrap();
    sender.send(2).unwrap();
    sender.send(3).unwrap();
});

println!("Going to sleep...");
thread::sleep(Duration::from_secs(2)); // block for two seconds

for x in receiver.try_iter() {
    println!("Got: {x}");
}
```

## Trait implementations

```rust
impl<'a, T: Debug + 'a> Debug for TryIter<'a, T>
impl<'a, T> Iterator for TryIter<'a, T>
```

Source: [`mpmc`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpmc/mod.rs#L816).
