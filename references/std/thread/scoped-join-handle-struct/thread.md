# `ScopedJoinHandle`: `thread`

```rust
#[must_use]
pub fn thread(&self) -> &Thread
```

`impl<'scope, T> ScopedJoinHandle<'scope, T>`. Stable since 1.63.0.

Extracts a handle to the underlying thread.

## Examples

```rust
use std::thread;

thread::scope(|s| {
    let t = s.spawn(|| {
        println!("hello");
    });
    println!("thread id: {:?}", t.thread().id());
});
```

Source: [`scoped.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/scoped.rs#L289).
