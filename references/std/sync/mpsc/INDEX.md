# `std::sync::mpsc` module

- Open when working with `Sender`, the sending-half of Rust's asynchronous `channel` type. [`std::sync::mpsc::Sender` struct, with its methods and its trait implementations](sender-struct/INDEX.md).
- Open when working with `SyncSender`, the sending-half of Rust's synchronous `sync_channel` type. [`std::sync::mpsc::SyncSender` struct, with its methods](sync-sender-struct/INDEX.md).
- Open when working with `Receiver`, the receiving half of Rust's `channel` (or `sync_channel`) type. [`std::sync::mpsc::Receiver` struct, with its methods](receiver-struct/INDEX.md).
- Open when choosing between an unbounded and a bounded channel, or asking why a send or receive returns an error. [`std::sync::mpsc` module: channel kinds and disconnection](mpsc-module-and-disconnection.md).
- Open when several threads send to one receiver, a rendezvous channel is needed, or a loop should end when senders are dropped. [`std::sync::mpsc`: usage examples](examples.md).
- Open when creating a channel with an unlimited buffer whose sender never waits. [`std::sync::mpsc::channel` function](channel-function.md).
- Open when creating a channel with a fixed buffer, or a rendezvous with a bound of 0, so that a fast producer waits. [`std::sync::mpsc::sync_channel` function](sync-channel-function.md).
- Open when `send` fails because the receiver is gone and the unsent message should be recovered. [`std::sync::mpsc::SendError` struct](send-error-struct.md).
- Open when working with `TrySendError`: this enumeration is the list of the possible error outcomes for the `try_send` method. [`std::sync::mpsc::TrySendError` enum](try-send-error-enum.md).
- Open when working with `RecvError`, an error returned from the `recv` function on a `Receiver`. [`std::sync::mpsc::RecvError` struct](recv-error-struct.md).
- Open when `?` or `into` turns a disconnected `recv` into the error of another receive method. [`RecvError`: conversion into `TryRecvError` and `RecvTimeoutError`](recv-error-conversions.md).
- Open when working with `RecvTimeoutError`: this enumeration is the list of possible errors that made `recv_timeout` unable to return data when called. [`std::sync::mpsc::RecvTimeoutError` enum](recv-timeout-error-enum.md).
- Open when working with `TryRecvError`: this enumeration is the list of the possible reasons that `try_recv` could not return data when called. [`std::sync::mpsc::TryRecvError` enum](try-recv-error-enum.md).
- Open when working with `Iter`, an iterator over messages on a `Receiver`, created by `iter`. [`std::sync::mpsc::Iter` struct](iter-struct.md).
- Open when working with `TryIter`, an iterator that attempts to yield all pending values for a `Receiver`, created by `try_iter`. [`std::sync::mpsc::TryIter` struct](try-iter-struct.md).
- Open when working with `IntoIter`, an owning iterator over messages on a `Receiver`, created by `into_iter`. [`std::sync::mpsc::IntoIter` struct](into-iter-struct.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
