# `std::thread::ThreadId` struct

```rust
pub struct ThreadId(/* private fields */);
```

`std::thread::ThreadId`. Stable since 1.19.0.

A unique identifier for a running thread.

A `ThreadId` is an opaque object that uniquely identifies each thread
created during the lifetime of a process. `ThreadId`s are guaranteed not to
be reused, even when a thread terminates. `ThreadId`s are under the control
of Rust's standard library and there may not be any relationship between
`ThreadId` and the underlying platform's notion of a thread identifier --
the two concepts cannot, therefore, be used interchangeably. A `ThreadId`
can be retrieved from the [`id`](thread-struct/id-and-os-id.md#id) method on a [`Thread`](thread-struct/thread-struct.md).

## Examples

```rust
use std::thread;

let other_thread = thread::spawn(|| {
    thread::current().id()
});

let other_thread_id = other_thread.join().unwrap();
assert!(thread::current().id() != other_thread_id);
```

## `as_u64`

```rust
#[must_use]
pub fn as_u64(&self) -> NonZero<u64>
```

`impl ThreadId`. Nightly-only: `thread_id_value`.

This returns a numeric identifier for the thread identified by this
`ThreadId`.

As noted in the documentation for the type itself, it is essentially an
opaque ID, but is guaranteed to be unique for each thread. The returned
value is entirely opaque -- only equality testing is stable. Note that
it is not guaranteed which values new threads will return, and this may
change across Rust versions.

## Trait implementations

```rust
impl Eq for ThreadId
impl StructuralPartialEq for ThreadId
impl PartialEq for ThreadId
impl Clone for ThreadId
impl Copy for ThreadId
impl Hash for ThreadId
impl Debug for ThreadId
```

Source: [`id.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/id.rs#L31).
