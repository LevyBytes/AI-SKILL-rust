# `JoinHandle`: `thread`

```rust
#[must_use]
pub fn thread(&self) -> &Thread
```

`impl<T> JoinHandle<T>`. Stable since 1.0.0.

Extracts a handle to the underlying thread.

## Examples

```rust
use std::thread;

let builder = thread::Builder::new();

let join_handle: thread::JoinHandle<_> = builder.spawn(|| {
    // some work here
}).unwrap();

let thread = join_handle.thread();
println!("thread id: {:?}", thread.id());
```

Source: [`join_handle.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/join_handle.rs#L97).
