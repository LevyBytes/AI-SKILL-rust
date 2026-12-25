# `std::sync::Barrier` struct

`std::sync::Barrier`.

```rust
pub struct Barrier { /* private fields */ }
```

Stable since 1.0.0.

A barrier enables multiple threads to synchronize the beginning
of some computation.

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

## Trait implementations

```rust
impl RefUnwindSafe for Barrier
impl Debug for Barrier
```

Source: [`barrier.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/barrier.rs#L29).
