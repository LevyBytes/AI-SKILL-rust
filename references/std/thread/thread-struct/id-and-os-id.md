# `Thread`: `id` and `os_id`

## `id`

```rust
#[must_use]
pub fn id(&self) -> ThreadId
```

`impl Thread`. Stable since 1.19.0.

Gets the thread's unique identifier.

### Examples

```rust
use std::thread;

let other_thread = thread::spawn(|| {
    thread::current().id()
});

let other_thread_id = other_thread.join().unwrap();
assert!(thread::current().id() != other_thread_id);
```

## `os_id`

```rust
#[must_use]
pub fn os_id(&self) -> Option<u64>
```

`impl Thread`. Nightly-only: `thread_os_id`.

Gets the id the operating system gave this thread, if it has one that can
be read.

This is the id that shows up in tools like `ps` and `top`, debuggers and
crash logs, unlike [`ThreadId`](../thread-id-struct.md), which has no guaranteed relationship to
it. On a platform with no OS-visible thread id, such as SGX, the value
may be some other per-thread value (there, the thread's address), which
such tools will not recognize. `None` means no id could be recorded: the
thread has not started running yet, or the platform has no way to read
one.

The operating system may reuse the id of a thread that has exited, and a
`Thread` handle can outlive the thread it refers to. After a `fork`, the
id recorded in the child process still refers to the parent's thread; it
is not re-read. Use the id only where a reused or stale id is harmless,
such as logging.

### Examples

```rust
#![feature(thread_os_id)]
use std::thread;

let spawned = thread::spawn(|| thread::current().os_id()).join().unwrap();
if spawned.is_some() {
    assert_ne!(spawned, thread::current().os_id());
}
```

Source: [`thread.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/thread.rs#L235).
