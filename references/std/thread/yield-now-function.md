# `std::thread::yield_now` function

```rust
pub fn yield_now()
```

`std::thread::yield_now`. Stable since 1.0.0.

Cooperatively gives up a timeslice to the OS scheduler.

This calls the underlying OS scheduler's yield primitive, signaling
that the calling thread is willing to give up its remaining timeslice
so that the OS may schedule other threads on the CPU.

A drawback of yielding in a loop is that if the OS does not have any
other ready threads to run on the current CPU, the thread will effectively
busy-wait, which wastes CPU time and energy.

Therefore, when waiting for events of interest, a programmer's first
choice should be to use synchronization devices such as [`channel`](../sync/mpsc/mpsc-module-and-disconnection.md)s,
[`Condvar`](../sync/poison/condvar-struct/condvar-struct.md)s, [`Mutex`](../sync/poison/mutex-struct/mutex-struct-and-examples.md)es or [`join`](join-handle-struct/join-and-is-finished.md#join) since these primitives are
implemented in a blocking manner, giving up the CPU until the event
of interest has occurred which avoids repeated yielding.

`yield_now` should thus be used only rarely, mostly in situations where
repeated polling is required because there is no other suitable way to
learn when an event of interest has occurred.

## Examples

```rust
use std::thread;

thread::yield_now();
```

Source: [`functions.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/functions.rs#L167).
