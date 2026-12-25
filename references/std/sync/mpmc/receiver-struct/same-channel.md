# `mpmc::Receiver`: `same_channel`

```rust
pub fn same_channel(&self, other: &Receiver<T>) -> bool
```

`impl<T> Receiver<T>`. Nightly-only: `mpmc_channel`.

Returns `true` if receivers belong to the same channel.

## Examples

```rust
#![feature(mpmc_channel)]

use std::sync::mpmc;

let (_, rx1) = mpmc::channel::<i32>();
let (_, rx2) = mpmc::channel::<i32>();

assert!(rx1.same_channel(&rx1));
assert!(!rx1.same_channel(&rx2));
```

Source: [`mpmc`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpmc/mod.rs#L1354).
