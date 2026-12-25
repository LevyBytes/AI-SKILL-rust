# `std::sync::mpmc::Sender` struct, with its methods

- Open when reading the declaration and main documentation of `Sender`, the sending-half of Rust's synchronous `channel` type. [`std::sync::mpmc::Sender` struct](sender-struct.md).
- Open when a producer must not wait when the buffer is full. [`mpmc::Sender`: `try_send`](try-send.md).
- Open when putting a message into a channel, waiting for room if it is bounded, or getting it back when no receiver is left. [`mpmc::Sender`: `send`](send.md).
- Open when a producer may wait for room in the buffer only for a limited time. [`mpmc::Sender`: `send_timeout` and `send_deadline`](send-timeout-and-send-deadline.md).
- Open when a producer checks whether its messages were consumed or the buffer has no room left. [`mpmc::Sender`: `is_empty` and `is_full`](is-empty-and-is-full.md).
- Open when a producer reports how many messages are queued and how many fit. [`mpmc::Sender`: `len` and `capacity`](len-and-capacity.md).
- Open when checking whether two senders were cloned from one another. [`mpmc::Sender`: `same_channel`](same-channel.md).
- Open when checking whether all receivers were dropped without sending. [`mpmc::Sender`: `is_disconnected`](is-disconnected.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
