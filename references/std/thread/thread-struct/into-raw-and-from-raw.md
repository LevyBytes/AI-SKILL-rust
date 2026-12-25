# `Thread`: `into_raw` and `from_raw`

## `into_raw`

```rust
pub fn into_raw(self) -> *const ()
```

`impl Thread`. Nightly-only: `thread_raw`.

Consumes the `Thread`, returning a raw pointer.

To avoid a memory leak the pointer must be converted
back into a `Thread` using [`Thread::from_raw`](#from_raw). The pointer is
guaranteed to be aligned to at least 8 bytes.

### Examples

```rust
#![feature(thread_raw)]

use std::thread::{self, Thread};

let thread = thread::current();
let id = thread.id();
let ptr = Thread::into_raw(thread);
unsafe {
    assert_eq!(Thread::from_raw(ptr).id(), id);
}
```

## `from_raw`

```rust
pub unsafe fn from_raw(ptr: *const ()) -> Thread
```

`impl Thread`. Nightly-only: `thread_raw`.

Constructs a `Thread` from a raw pointer.

The raw pointer must have been previously returned
by a call to [`Thread::into_raw`](#into_raw).

### Safety

This function is unsafe because improper use may lead
to memory unsafety, even if the returned `Thread` is never
accessed.

Creating a `Thread` from a pointer other than one returned
from [`Thread::into_raw`](#into_raw) is **undefined behavior**.

Calling this function twice on the same raw pointer can lead
to a double-free if both `Thread` instances are dropped.

Source: [`thread.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/thread.rs#L343).
