# `std::task::LocalWaker` struct and its methods

- Open when a single-threaded executor wants a wake handle that stays on its thread and avoids synchronization cost. [`std::task::LocalWaker` struct](local-waker-struct.md).
- Open when an event has arrived and the waiting task should be polled again, with or without giving up the handle. [`LocalWaker`: `wake` and `wake_by_ref`](wake-and-wake-by-ref.md).
- Open when a stored handle should be replaced only if it belongs to another task. [`LocalWaker`: `will_wake`](will-wake.md).
- Open when an executor builds its own handle from a data pointer and vtable, or from a plain function. [`LocalWaker`: creating with `new`, `from_raw` and `from_fn_ptr`](new-from-raw-and-from-fn-ptr.md).
- Open when a test or busy loop polls a future and does not care about being woken. [`LocalWaker`: `noop`](noop.md).
- Open when code needs the data pointer or function table that a handle was built from. [`LocalWaker`: `data` and `vtable`](data-and-vtable.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
