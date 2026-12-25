# `std::sync`: overview of higher-level synchronization objects

## Higher-level synchronization objects

Most of the low-level synchronization primitives are quite error-prone and
inconvenient to use, which is why the standard library also exposes some
higher-level synchronization objects.

These abstractions can be built out of lower-level primitives.
For efficiency, the sync objects in the standard library are usually
implemented with help from the operating system's kernel, which is
able to reschedule the threads while they are blocked on acquiring
a lock.

The following is an overview of the available synchronization
objects:

- [`Arc`](../../alloc/sync/arc-struct/arc-struct.md): Atomically Reference-Counted pointer, which can be used
  in multithreaded environments to prolong the lifetime of some
  data until all the threads have finished using it.

- [`Barrier`](barrier-struct/barrier-struct.md): Ensures multiple threads will wait for each other
  to reach a point in the program, before continuing execution all
  together.

- [`Condvar`](poison/condvar-struct/condvar-struct.md): Condition Variable, providing the ability to block
  a thread while waiting for an event to occur.

- [`mpsc`](mpsc/mpsc-module-and-disconnection.md): Multi-producer, single-consumer queues, used for
  message-based communication. Can provide a lightweight
  inter-thread synchronisation mechanism, at the cost of some
  extra memory.

- [`mpmc`](mpmc/mpmc-module-and-disconnection.md): Multi-producer, multi-consumer queues, used for
  message-based communication. Can provide a lightweight
  inter-thread synchronisation mechanism, at the cost of some
  extra memory.

- [`Mutex`](poison/mutex-struct/mutex-struct-and-examples.md): Mutual Exclusion mechanism, which ensures that at
  most one thread at a time is able to access some data.

- [`Once`](once-struct/once-struct.md): Used for a thread-safe, one-time global initialization routine.
  Mostly useful for implementing other types like [`OnceLock`](once-lock-struct/once-lock-struct.md).

- [`OnceLock`](once-lock-struct/once-lock-struct.md): Used for thread-safe, one-time initialization of a
  variable, with potentially different initializers based on the caller.

- [`LazyLock`](lazy-lock-struct/lazy-lock-struct.md): Used for thread-safe, one-time initialization of a
  variable, using one nullary initializer function provided at creation.

- [`RwLock`](poison/rw-lock-struct/rw-lock-struct.md): Provides a mutual exclusion mechanism which allows
  multiple readers at the same time, while allowing only one
  writer at a time. In some cases, this can be more efficient than
  a mutex.

Source: [`sync`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mod.rs).
