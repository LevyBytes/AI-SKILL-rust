# `std::task` module: `Context`, `Poll` and wakers

- Open when a hand-written `poll` reads the waker from its `cx` argument, or an executor creates that argument. [`std::task::Context` struct and the `core::task` module](context-struct.md).
- Open when a poll result is tested, or its value or error is converted. [`std::task::Poll` enum and its methods](poll-enum/INDEX.md).
- Open when `Waker` is created, stored, compared or woken. [`std::task::Waker` struct and its methods](waker-struct/INDEX.md).
- Open when `LocalWaker` is created, stored, compared or woken. [`std::task::LocalWaker` struct and its methods](local-waker-struct/INDEX.md).
- Open when a `poll` function should return early while an inner poll is still pending. [`std::task::ready` macro](ready-macro.md).
- Open when an executor builds a waker from a data pointer and a function table. [`std::task::RawWaker` struct](raw-waker-struct.md).
- Open when an executor defines its own wake behavior and needs the thread-safety rules of the function table. [`std::task::RawWakerVTable` struct](raw-waker-vtable-struct.md).
- Open when writing the `clone`, `wake`, `wake_by_ref` and `drop` functions of a custom waker. [`RawWakerVTable`: `new`](raw-waker-vtable-new.md).
- Open when a `Context` with a local waker or extension data is built. [`std::task::ContextBuilder` struct and its methods](context-builder-struct/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
