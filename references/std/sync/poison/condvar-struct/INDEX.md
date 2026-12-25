# `std::sync::poison::Condvar` struct, with its methods

- Open when working with `Condvar`, a Condition Variable. [`std::sync::poison::Condvar` struct](condvar-struct.md).
- Open when creating the condition variable that threads will wait on. [`Condvar`: `new` and `Default`](new-and-default.md).
- Open when sleeping until another thread signals a change, inside a loop that rechecks the condition. [`Condvar`: `wait`](wait.md).
- Open when sleeping until a condition on the locked data turns false, without writing the recheck loop. [`Condvar`: `wait_while`](wait-while.md).
- Open when replacing the deprecated wait that takes milliseconds as a number. [`Condvar`: `wait_timeout_ms`](wait-timeout-ms.md).
- Open when waiting for a signal for at most a `Duration` and checking afterwards whether time ran out. [`Condvar`: `wait_timeout`](wait-timeout.md).
- Open when waiting with a time limit until a closure over the locked data returns false. [`Condvar`: `wait_timeout_while`](wait-timeout-while.md).
- Open when waking one or every waiting thread after changing the shared state. [`Condvar`: `notify_one` and `notify_all`](notify-one-and-notify-all.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
