# `Thread`: `name`

```rust
#[must_use]
pub fn name(&self) -> Option<&str>
```

`impl Thread`. Stable since 1.0.0.

Gets the thread's name.

For more information about named threads, see
[this module-level documentation](../configuring-threads-names-and-stack-size.md#naming-threads).

## Examples

Threads by default have no name specified:

```rust
use std::thread;

let builder = thread::Builder::new();

let handler = builder.spawn(|| {
    assert!(thread::current().name().is_none());
}).unwrap();

handler.join().unwrap();
```

Thread with a specified name:

```rust
use std::thread;

let builder = thread::Builder::new()
    .name("foo".into());

let handler = builder.spawn(|| {
    assert_eq!(thread::current().name(), Some("foo"))
}).unwrap();

handler.join().unwrap();
```

Source: [`thread.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/thread.rs#L312).
