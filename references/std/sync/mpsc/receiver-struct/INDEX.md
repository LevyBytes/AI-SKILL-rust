# `std::sync::mpsc::Receiver` struct, with its methods

- Open when reading the declaration and main documentation of `Receiver`, the receiving half of Rust's `channel` (or `sync_channel`) type. [`std::sync::mpsc::Receiver` struct](receiver-struct.md).
- Open when polling a channel inside another loop without waiting. [`mpsc::Receiver`: `try_recv`](try-recv.md).
- Open when a thread should block until the next message arrives or every sender is gone. [`mpsc::Receiver`: `recv`](recv.md).
- Open when waiting for a message for at most a given `Duration`. [`mpsc::Receiver`: `recv_timeout`](recv-timeout.md).
- Open when waiting for messages until a fixed `Instant`, for example across several receives. [`mpsc::Receiver`: `recv_deadline`](recv-deadline.md).
- Open when processing messages in a `for` loop until the channel closes, or only those already waiting. [`mpsc::Receiver`: `iter` and `try_iter`](iter-and-try-iter.md).
- Open when checking whether all senders were dropped without receiving. [`mpsc::Receiver`: `is_disconnected`](is-disconnected.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
