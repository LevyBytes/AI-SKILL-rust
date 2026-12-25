# Unwinding

- Open when choosing between `Option`, `Result`, panic and abort, or a panic would cross into C. [Unwinding: how Rust reports each kind of failure](unwinding.md).
- Open when reviewing unsafe code that calls user code which can panic. [Exception Safety: minimal and maximal](exception-safety.md).
- Open when the length is set before the elements are cloned. [`Vec::push_all`: a panic in the middle of an update](vec-push-all.md).
- Open when an element is moved out of an array while user code runs. [`BinaryHeap::sift_up`: keeping a hole consistent when a comparison panics](binary-heap-sift-up.md).
- Open when a lock returns an error after another thread panicked while holding it. [Poisoning of `Mutex`](poisoning.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
