# `mpmc::Sender`: `is_disconnected`

```rust
pub fn is_disconnected(&self) -> bool
```

`impl<T> Sender<T>`. Nightly-only: `mpmc_channel`.

Returns `true` if the channel is disconnected.

Note that a return value of `false` does not guarantee the channel will
remain connected. The channel may be disconnected immediately after this method
returns, so a subsequent [`Sender::send`](send.md) may still fail with [`SendError`](../../mpsc/send-error-struct.md).

## Examples

```rust
#![feature(mpmc_channel)]

use std::sync::mpmc::channel;

let (tx, rx) = channel::<i32>();
assert!(!tx.is_disconnected());
drop(rx);
assert!(tx.is_disconnected());
```

Source: [`mpmc`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpmc/mod.rs#L654).
