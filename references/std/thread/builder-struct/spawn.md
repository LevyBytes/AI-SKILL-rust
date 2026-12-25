# `Builder`: `spawn`

```rust
pub fn spawn<F, T>(self, f: F) -> Result<JoinHandle<T>>
where
    F: FnOnce() -> T + Send + 'static,
    T: Send + 'static,
```

`impl Builder`. Stable since 1.0.0.

Spawns a new thread by taking ownership of the `Builder`, and returns an
[`io::Result`](../../../core/io/result-alias.md) to its [`JoinHandle`](../join-handle-struct/join-handle-struct.md).

The spawned thread may outlive the caller (unless the caller thread
is the main thread; the whole process is terminated when the main
thread finishes). The join handle can be used to block on
termination of the spawned thread, including recovering its panics.

For a more complete documentation see [`thread::spawn`](../spawn-function.md).

## Errors

Unlike the [`spawn`](../spawn-function.md) free function, this method yields an
[`io::Result`](../../../core/io/result-alias.md) to capture any failure to create the thread at
the OS level.

## Panics

Panics if a thread name was set and it contained null bytes.

## Examples

```rust
use std::thread;

let builder = thread::Builder::new();

let handler = builder.spawn(|| {
    // thread code
}).unwrap();

handler.join().unwrap();
```

Source: [`builder.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/builder.rs#L185).
