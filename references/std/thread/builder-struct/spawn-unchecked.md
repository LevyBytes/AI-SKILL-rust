# `Builder`: `spawn_unchecked`

```rust
pub unsafe fn spawn_unchecked<F, T>(self, f: F) -> Result<JoinHandle<T>>
where
    F: FnOnce() -> T + Send,
    T: Send,
```

`impl Builder`. Stable since 1.82.0.

Spawns a new thread without any lifetime restrictions by taking ownership
of the `Builder`, and returns an [`io::Result`](../../../core/io/result-alias.md) to its [`JoinHandle`](../join-handle-struct/join-handle-struct.md).

The spawned thread may outlive the caller (unless the caller thread
is the main thread; the whole process is terminated when the main
thread finishes). The join handle can be used to block on
termination of the spawned thread, including recovering its panics.

This method is identical to [`thread::Builder::spawn`](spawn.md),
except for the relaxed lifetime bounds, which render it unsafe.
For a more complete documentation see [`thread::spawn`](../spawn-function.md).

## Errors

Unlike the [`spawn`](../spawn-function.md) free function, this method yields an
[`io::Result`](../../../core/io/result-alias.md) to capture any failure to create the thread at
the OS level.

## Panics

Panics if a thread name was set and it contained null bytes.

## Safety

The caller has to ensure that the spawned thread does not outlive any
references in the supplied thread closure and its return type.
This can be guaranteed in two ways:

- ensure that [`join`](../join-handle-struct/join-and-is-finished.md#join) is called before any referenced
data is dropped
- use only types with `'static` lifetime bounds, i.e., those with no or only
`'static` references (both [`thread::Builder::spawn`](spawn.md)
and [`thread::spawn`](../spawn-function.md) enforce this property statically)

## Examples

```rust
use std::thread;

let builder = thread::Builder::new();

let x = 1;
let thread_x = &x;

let handler = unsafe {
    builder.spawn_unchecked(move || {
        println!("x = {}", *thread_x);
    }).unwrap()
};

// caller has to ensure `join()` is called, otherwise
// it is possible to access freed memory if `x` gets
// dropped before the thread closure is executed!
handler.join().unwrap();
```

Source: [`builder.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/thread/builder.rs#L254).
