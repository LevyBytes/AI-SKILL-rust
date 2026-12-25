# `std::thread` module: configuring threads, names and stack size

## Configuring threads

A new thread can be configured before it is spawned via the [`Builder`](builder-struct/builder-struct.md) type,
which currently allows you to set the name and stack size for the thread:

```rust
# #![allow(unused_must_use)]
use std::thread;

thread::Builder::new().name("thread1".to_string()).spawn(move || {
    println!("Hello, world!");
});
```

## Naming threads

Threads are able to have associated names for identification purposes. By default, spawned
threads are unnamed. To specify a name for a thread, build the thread with [`Builder`](builder-struct/builder-struct.md) and pass
the desired thread name to [`Builder::name`](builder-struct/new-name-stack-size-and-no-hooks.md#name). To retrieve the thread name from within the
thread, use [`Thread::name`](thread-struct/name.md). A couple of examples where the name of a thread gets used:

* If a panic occurs in a named thread, the thread name will be printed in the panic message.
* The thread name is provided to the OS where applicable (e.g., `pthread_setname_np` in
  unix-like platforms).

## Stack size

The default stack size is platform-dependent and subject to change.
Currently, it is 2 MiB on all Tier-1 platforms.

There are two ways to manually specify the stack size for spawned threads:

* Build the thread with [`Builder`](builder-struct/builder-struct.md) and pass the desired stack size to [`Builder::stack_size`](builder-struct/new-name-stack-size-and-no-hooks.md#stack_size).
* Set the `RUST_MIN_STACK` environment variable to an integer representing the desired stack
  size (in bytes). Note that setting [`Builder::stack_size`](builder-struct/new-name-stack-size-and-no-hooks.md#stack_size) will override this. Be aware that
  changes to `RUST_MIN_STACK` may be ignored after program start.

Note that the stack size of the main thread is *not* determined by Rust.

Source: [`thread`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/mod.rs).
