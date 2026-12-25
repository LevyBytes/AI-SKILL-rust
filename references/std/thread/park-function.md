# `std::thread::park` function

```rust
pub fn park()
```

`std::thread::park`. Stable since 1.0.0.

Blocks unless or until the current thread's token is made available.

A call to `park` does not guarantee that the thread will remain parked
forever, and callers should be prepared for this possibility. However,
it is guaranteed that this function will not panic (it may abort the
process if the implementation encounters some rare errors).

## `park` and `unpark`

Every thread is equipped with some basic low-level blocking support, via the
`thread::park` function and [`thread::Thread::unpark`](thread-struct/unpark.md)
method. `park` blocks the current thread, which can then be resumed from
another thread by calling the [`unpark`](thread-struct/unpark.md) method on the blocked thread's
handle.

Conceptually, each [`Thread`](thread-struct/thread-struct.md) handle has an associated token, which is
initially not present:

* The `thread::park` function blocks the current thread unless or
  until the token is available for its thread handle, at which point it
  atomically consumes the token. It may also return *spuriously*, without
  consuming the token. [`thread::park_timeout`](park-timeout-and-park-timeout-ms.md#park_timeout) does the same, but allows
  specifying a maximum time to block the thread for.

* The [`unpark`](thread-struct/unpark.md) method on a [`Thread`](thread-struct/thread-struct.md) atomically makes the token available
  if it wasn't already. Because the token can be held by a thread even if it is currently not
  parked, [`unpark`](thread-struct/unpark.md) followed by `park` will result in the second call returning immediately.
  However, note that to rely on this guarantee, you need to make sure that your `unpark` happens
  after all `park` that may be done by other data structures!

The API is typically used by acquiring a handle to the current thread, placing that handle in a
shared data structure so that other threads can find it, and then `park`ing in a loop. When some
desired condition is met, another thread calls [`unpark`](thread-struct/unpark.md) on the handle. The last bullet point
above guarantees that even if the `unpark` occurs before the thread is finished `park`ing, it
will be woken up properly.

Note that the coordination via the shared data structure is crucial: If you `unpark` a thread
without first establishing that it is about to be `park`ing within your code, that `unpark` may
get consumed by a *different* `park` in the same thread, leading to a deadlock. This also means
you must not call unknown code between setting up for parking and calling `park`; for instance,
if you invoke `println!`, that may itself call `park` and thus consume your `unpark` and cause a
deadlock.

The motivation for this design is twofold:

* It avoids the need to allocate mutexes and condvars when building new
  synchronization primitives; the threads already provide basic
  blocking/signaling.

* It can be implemented very efficiently on many platforms.

## Memory Ordering

Calls to `unpark` _synchronize-with_ calls to `park`, meaning that memory
operations performed before a call to `unpark` are made visible to the thread that
consumes the token and returns from `park`. Note that all `park` and `unpark`
operations for a given thread form a total order and _all_ prior `unpark` operations
synchronize-with `park`.

In atomic ordering terms, `unpark` performs a `Release` operation and `park`
performs the corresponding `Acquire` operation. Calls to `unpark` for the same
thread form a [release sequence](https://en.cppreference.com/w/cpp/atomic/memory_order#Release_sequence).

Note that being unblocked does not imply a call was made to `unpark`, because
wakeups can also be spurious. For example, a valid, but inefficient,
implementation could have `park` and `unpark` return immediately without doing anything,
making *all* wakeups spurious.

## Examples

The full example is in [park-function-example.rs](../../../assets/std/park-function-example.rs), 46 lines.

Source: [`functions.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/functions.rs#L532).
