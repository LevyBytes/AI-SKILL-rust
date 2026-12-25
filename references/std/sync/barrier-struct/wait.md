# `Barrier`: `wait`

```rust
pub fn wait(&self) -> BarrierWaitResult
```

`impl Barrier`. Stable since 1.0.0.

Blocks the current thread until all threads have rendezvoused here.

Barriers are re-usable after all threads have rendezvoused once, and can
be used continuously.

A single (arbitrary) thread will receive a [`BarrierWaitResult`](../barrier-wait-result-struct.md) that
returns `true` from [`BarrierWaitResult::is_leader()`](../barrier-wait-result-struct.md#is_leader) when returning
from this function, and all other threads will receive a result that
will return `false` from [`BarrierWaitResult::is_leader()`](../barrier-wait-result-struct.md#is_leader).

## Examples

```rust
use std::sync::Barrier;
use std::thread;

let n = 10;
let barrier = Barrier::new(n);
thread::scope(|s| {
    for _ in 0..n {
        // The same messages will be printed together.
        // You will NOT see any interleaving.
        s.spawn(|| {
            println!("before wait");
            barrier.wait();
            println!("after wait");
        });
    }
});
```

Source: [`barrier.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/barrier.rs#L123).
