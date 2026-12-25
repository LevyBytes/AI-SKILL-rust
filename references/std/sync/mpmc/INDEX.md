# `std::sync::mpmc` module

- Open when working with `Sender`, the sending-half of Rust's synchronous `channel` type. [`std::sync::mpmc::Sender` struct, with its methods](sender-struct/INDEX.md).
- Open when working with `Receiver`, the receiving half of Rust's `channel` (or `sync_channel`) type. [`std::sync::mpmc::Receiver` struct, with its methods](receiver-struct/INDEX.md).
- Open when choosing between an unbounded and a bounded channel, or asking why a send or receive returns an error. [`std::sync::mpmc` module: channel kinds and disconnection](mpmc-module-and-disconnection.md).
- Open when several worker threads should take jobs from one queue, or a receive fails because the sender panicked. [`std::sync::mpmc`: usage examples](examples.md).
- Open when creating a channel with an unlimited buffer whose sender never waits. [`std::sync::mpmc::channel` function](channel-function.md).
- Open when creating a channel with a fixed buffer, or a rendezvous with a bound of 0, so that a fast producer waits. [`std::sync::mpmc::sync_channel` function](sync-channel-function.md).
- Open when working with `SendTimeoutError`, an error returned from the `send_timeout` method. [`std::sync::mpmc::SendTimeoutError` enum](send-timeout-error-enum.md).
- Open when working with `Iter`, an iterator over messages on a `Receiver`, created by `iter`. [`std::sync::mpmc::Iter` struct](iter-struct.md).
- Open when working with `TryIter`, an iterator that attempts to yield all pending values for a `Receiver`, created by `try_iter`. [`std::sync::mpmc::TryIter` struct](try-iter-struct.md).
- Open when working with `IntoIter`, an owning iterator over messages on a `Receiver`, created by `into_iter`. [`std::sync::mpmc::IntoIter` struct](into-iter-struct.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
