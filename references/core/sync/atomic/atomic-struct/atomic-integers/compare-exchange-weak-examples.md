# Atomic integers: examples of `compare_exchange_weak` for `i128` and `u128`

## Examples for `i128` and `u128`

```rust
#![feature(integer_atomics)]

use std::sync::atomic::{AtomicI128, Ordering};

let val = AtomicI128::new(4);

let mut old = val.load(Ordering::Relaxed);
loop {
    let new = old * 2;
    match val.compare_exchange_weak(old, new, Ordering::SeqCst, Ordering::Relaxed) {
        Ok(_) => break,
        Err(x) => old = x,
    }
}
```

Source: [`atomic.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/sync/atomic.rs#L4021).
