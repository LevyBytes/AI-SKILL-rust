# `std::thread::spawn`: examples and notes

## Examples

Creating a thread.

```rust
use std::thread;

let handler = thread::spawn(|| {
    // thread code
});

handler.join().unwrap();
```

As mentioned in the module documentation, threads are usually made to
communicate using [`channels`](../sync/mpsc/mpsc-module-and-disconnection.md), here is how it usually looks.

This example also shows how to use `move`, in order to give ownership
of values to a thread.

```rust
use std::thread;
use std::sync::mpsc::channel;

let (tx, rx) = channel();

let sender = thread::spawn(move || {
    tx.send("Hello, thread".to_owned())
        .expect("Unable to send on channel");
});

let receiver = thread::spawn(move || {
    let value = rx.recv().expect("Unable to receive from channel");
    println!("{value}");
});

sender.join().expect("The sender thread has panicked");
receiver.join().expect("The receiver thread has panicked");
```

A thread can also return a value through its [`JoinHandle`](join-handle-struct/join-handle-struct.md), you can use
this to make asynchronous computations (futures might be more appropriate
though).

```rust
use std::thread;

let computation = thread::spawn(|| {
    // Some expensive computation.
    42
});

let result = computation.join().unwrap();
println!("{result}");
```

## Notes

This function has the same minimal guarantee regarding "foreign" unwinding operations (e.g.
an exception thrown from C++ code, or a `panic!` in Rust code compiled or linked with a
different runtime) as [`catch_unwind`](../panic/catch-unwind-function.md); namely, if the thread created with `thread::spawn`
unwinds all the way to the root with such an exception, one of two behaviors are possible,
and it is unspecified which will occur:

* The process aborts.
* The process does not abort, and [`join`](join-handle-struct/join-and-is-finished.md#join) will return a `Result::Err`
  containing an opaque type.

Source: [`functions.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/functions.rs#L125).
