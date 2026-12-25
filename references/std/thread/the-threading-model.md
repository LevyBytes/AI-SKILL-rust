# `std::thread` module: the threading model

Module `std::thread`.

Stable since 1.0.0.

Native threads.

## The threading model

An executing Rust program consists of a collection of native OS threads,
each with their own stack and local state. Threads can be named, and
provide some built-in support for low-level synchronization.

Communication between threads can be done through
[channels](../sync/mpsc/mpsc-module-and-disconnection.md), Rust's message-passing types, along with [other forms of thread
synchronization](../sync/the-need-for-synchronization.md) and shared-memory data
structures. In particular, types that are guaranteed to be
threadsafe are easily shared between threads using the
atomically-reference-counted container, [`Arc`](../../alloc/sync/arc-struct/arc-struct.md).

Fatal logic errors in Rust cause *thread panic*, during which
a thread will unwind the stack, running destructors and freeing
owned resources. While not meant as a 'try/catch' mechanism, panics
in Rust can nonetheless be caught (unless compiling with `panic=abort`) with
[`catch_unwind`](../panic/catch-unwind-function.md) and recovered
from, or alternatively be resumed with
[`resume_unwind`](../panic/resume-unwind-function.md). If the panic
is not caught the thread will exit, but the panic may optionally be
detected from a different thread with [`join`](join-handle-struct/join-and-is-finished.md#join). If the main thread panics
without the panic being caught, the application will exit with a
non-zero exit code.

When the main thread of a Rust program terminates, the entire program shuts
down, even if other threads are still running, and any destructors on the
remaining threads' stacks may not be executed.  However, this module
provides convenient facilities for automatically waiting for the
termination of a thread (i.e., join).

Source: [`thread`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/mod.rs).
