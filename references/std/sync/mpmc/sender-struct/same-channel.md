# `mpmc::Sender`: `same_channel`

```rust
pub fn same_channel(&self, other: &Sender<T>) -> bool
```

`impl<T> Sender<T>`. Nightly-only: `mpmc_channel`.

Returns `true` if senders belong to the same channel.

## Examples

```rust
#![feature(mpmc_channel)]

use std::sync::mpmc;

let (tx1, _) = mpmc::channel::<i32>();
let (tx2, _) = mpmc::channel::<i32>();

assert!(tx1.same_channel(&tx1));
assert!(!tx1.same_channel(&tx2));
```

Source: [`mpmc`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpmc/mod.rs#L626).
