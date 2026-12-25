# `std::sync::mpmc::Receiver` struct, with its methods

- Open when reading the declaration and main documentation of `Receiver`, the receiving half of Rust's `channel` (or `sync_channel`) type. [`std::sync::mpmc::Receiver` struct](receiver-struct.md).
- Open when polling a channel inside another loop without waiting. [`mpmc::Receiver`: `try_recv`](try-recv.md).
- Open when a thread should block until the next message arrives or every sender is gone. [`mpmc::Receiver`: `recv`](recv.md).
- Open when waiting for a message for at most a given `Duration`. [`mpmc::Receiver`: `recv_timeout`](recv-timeout.md).
- Open when waiting for messages until a fixed `Instant`, for example across several receives. [`mpmc::Receiver`: `recv_deadline`](recv-deadline.md).
- Open when processing messages in a `for` loop until the channel closes, or only those already waiting. [`mpmc::Receiver`: `iter` and `try_iter`](iter-and-try-iter.md).
- Open when a consumer checks whether messages are waiting or the buffer has no room left. [`mpmc::Receiver`: `is_empty` and `is_full`](is-empty-and-is-full.md).
- Open when a consumer reports how many messages are queued and how many fit. [`mpmc::Receiver`: `len` and `capacity`](len-and-capacity.md).
- Open when checking whether two receivers were cloned from one another. [`mpmc::Receiver`: `same_channel`](same-channel.md).
- Open when checking whether all senders were dropped without receiving. [`mpmc::Receiver`: `is_disconnected`](is-disconnected.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
