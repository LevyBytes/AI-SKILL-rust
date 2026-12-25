# `std::sync::nonpoison::Condvar` struct, with its methods

- Open when working with `Condvar`, a Condition Variable. [`std::sync::nonpoison::Condvar` struct](condvar-struct.md).
- Open when creating the condition variable that threads will wait on. [`nonpoison::Condvar`: `new` and `Default`](new-and-default.md).
- Open when sleeping until another thread signals a change, inside a loop that rechecks the condition. [`nonpoison::Condvar`: `wait`](wait.md).
- Open when sleeping until a condition on the locked data turns false, without writing the recheck loop. [`nonpoison::Condvar`: `wait_while`](wait-while.md).
- Open when waiting for a signal for at most a `Duration` and checking afterwards whether time ran out. [`nonpoison::Condvar`: `wait_timeout`](wait-timeout.md).
- Open when waiting with a time limit until a closure over the locked data returns false. [`nonpoison::Condvar`: `wait_timeout_while`](wait-timeout-while.md).
- Open when waking one or every waiting thread after changing the shared state. [`nonpoison::Condvar`: `notify_one` and `notify_all`](notify-one-and-notify-all.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
