# `mpsc::Sender`: `Clone`

```rust
impl<T> Clone for Sender<T> {
    fn clone(&self) -> Sender<T>;
}
```

Stable since 1.0.0.

Clone a sender to send to other threads.

Note, be aware of the lifetime of the sender because all senders
(including the original) need to be dropped in order for
[`Receiver::recv`](../receiver-struct/recv.md) to stop blocking.

Source: [`mpsc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/sync/mpsc.rs#L646).
