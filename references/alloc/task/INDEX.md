# `alloc::task` module

- Open when choosing what to use from `alloc::task`: types and Traits for working with asynchronous tasks. [`alloc::task` module](task-module.md).
- Open when implementing, calling or bounding on `LocalWake`, an analogous trait to `Wake` but used to construct a `LocalWaker`. [`std::task::LocalWake` trait](local-wake-trait.md).
- Open when an executor or test needs a `Waker` or `LocalWaker` and a closure is enough, without implementing `Wake`. [`alloc::task`: making a waker from a closure with `waker_fn` and `local_waker_fn`](waker-fn-and-local-waker-fn.md).
- Open when implementing, calling or bounding on `Wake`, the implementation of waking a task on an executor. [`std::task::Wake` trait](wake-trait.md).
- Open when implementing the two methods that reschedule a task, one consuming the `Arc` and one borrowing it. [`Wake`: the methods `wake` and `wake_by_ref`](wake-and-wake-by-ref.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
