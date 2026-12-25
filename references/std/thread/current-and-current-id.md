# `std::thread::current` and `current_id`

## `current`

```rust
#[must_use]
pub fn current() -> Thread
```

`std::thread::current`. Stable since 1.0.0.

Gets a handle to the thread that invokes it.

### Examples

Getting a handle to the current thread with `thread::current()`:

```rust
use std::thread;

let handler = thread::Builder::new()
    .name("named thread".into())
    .spawn(|| {
        let handle = thread::current();
        assert_eq!(handle.name(), Some("named thread"));
    })
    .unwrap();

handler.join().unwrap();
```

## `current_id`

```rust
#[must_use]
pub fn current_id() -> ThreadId
```

`std::thread::current_id`. Nightly-only: `current_thread_id`.

Gets the unique identifier of the thread which invokes it.

Calling this function may be more efficient than accessing the current
thread id through the current thread handle. i.e. `thread::current().id()`.

This function will always succeed, will always return the same value for
one thread and is guaranteed not to call the global allocator.

### Examples

```rust
#![feature(current_thread_id)]

use std::thread;

let other_thread = thread::spawn(|| {
    thread::current_id()
});

let other_thread_id = other_thread.join().unwrap();
assert_ne!(thread::current_id(), other_thread_id);
```

Source: [`current.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/current.rs#L277).
