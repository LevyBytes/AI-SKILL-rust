# `std::task::Waker` struct and its methods

- Open when a future stores the handle that tells its executor to poll again. [`std::task::Waker` struct](waker-struct.md).
- Open when an event has arrived and the waiting task should be polled again, with or without giving up the handle. [`Waker`: `wake` and `wake_by_ref`](wake-and-wake-by-ref.md).
- Open when a stored handle should be replaced only if it belongs to another task. [`Waker`: `will_wake`](will-wake.md).
- Open when an executor builds its own handle from a data pointer and vtable, or from a plain function. [`Waker`: creating with `new`, `from_raw` and `from_fn_ptr`](new-from-raw-and-from-fn-ptr.md).
- Open when a test or busy loop polls a future and does not care about being woken. [`Waker`: `noop`](noop.md).
- Open when code needs the data pointer or function table that a handle was built from. [`Waker`: `data` and `vtable`](data-and-vtable.md).
- Open when a future updates its stored waker on every poll and should skip needless copies. [`Waker`: `Clone` and refreshing with `clone_from`](clone-from.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
