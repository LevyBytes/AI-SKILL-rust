# `Barrier`: `new`

```rust
#[must_use]
pub const fn new(n: usize) -> Barrier
```

`impl Barrier`. Stable since 1.0.0; const since 1.78.0.

Creates a new barrier that can block a given number of threads.

A barrier will block all threads which call [`wait()`](wait.md) until the `n`th thread calls [`wait()`](wait.md),
and then wake up all threads at once.

## Examples

```rust
use std::sync::Barrier;

let barrier = Barrier::new(10);
```

Source: [`barrier.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/barrier.rs#L84).
