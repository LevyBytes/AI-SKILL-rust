# `std::process::Child` struct and its methods

- Open when a spawned process keeps running after its handle is dropped, stays a zombie, or its pipes must be taken. [`std::process::Child` struct and its `stdin`, `stdout` and `stderr` fields](child-struct.md).
- Open when a running child must be ended by force. [`Child`: `kill`](kill.md).
- Open when the PID of a spawned process is needed. [`Child`: `id`](id.md).
- Open when a child's exit status is wanted, either blocking until it ends or polling, for example with a timeout. [`Child`: `wait` and `try_wait`](wait-and-try-wait.md).
- Open when a spawned child's piped output should be collected until it exits, without a deadlock. [`Child`: `wait_with_output`](wait-with-output.md).
- Open when the Windows process handle of a child is needed, or a bound depends on this type. [Traits implemented by `Child`, and its conversion into `OwnedHandle`](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
