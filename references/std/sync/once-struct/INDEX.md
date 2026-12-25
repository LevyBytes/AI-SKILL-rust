# `std::sync::Once` struct, with its methods

- Open when reading the declaration and main documentation of `Once`, a low-level synchronization primitive for one-time global execution. [`std::sync::Once` struct](once-struct.md).
- Open when declaring a `static` that guards one-time setup. [`Once`: `new` and `Default`](new-and-default.md).
- Open when `Once` code must perform an initialization routine once and only once. [`Once`: `call_once`](call-once.md).
- Open when `Once` code must perform the same function as `call_once()` except ignores poisoning. [`Once`: `call_once_force`](call-once-force.md).
- Open when `Once` code must return `true` if some `call_once()` call has completed successfully. [`Once`: `is_completed`](is-completed.md).
- Open when a thread must block until another one has finished the setup, with or without a panic on poisoning. [`Once`: `wait` and `wait_force`](wait-and-wait-force.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
