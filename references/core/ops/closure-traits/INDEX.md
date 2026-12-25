# Closure and function pointer traits

- Open when implementing, calling or bounding on `Fn`, the version of the call operator that takes an immutable receiver. [`std::ops::Fn` trait](fn-trait.md).
- Open when implementing, calling or bounding on `FnMut`, the version of the call operator that takes a mutable receiver. [`std::ops::FnMut` trait](fn-mut-trait.md).
- Open when implementing, calling or bounding on `FnOnce`, the version of the call operator that takes a by-value receiver. [`std::ops::FnOnce` trait](fn-once-trait.md).
- Open when a function accepts a closure that changes captured state or may run only once. [`std::ops`: passing `FnMut` and `FnOnce` closures as parameters](passing-fn-mut-and-fn-once-closures.md).
- Open when implementing, calling or bounding on `AsyncFn`, an async-aware version of the `Fn` trait. [`std::ops::AsyncFn` trait](async-fn-trait.md).
- Open when implementing, calling or bounding on `AsyncFnMut`, an async-aware version of the `FnMut` trait. [`std::ops::AsyncFnMut` trait](async-fnmut-trait.md).
- Open when implementing, calling or bounding on `AsyncFnOnce`, an async-aware version of the `FnOnce` trait. [`std::ops::AsyncFnOnce` trait](async-fnonce-trait.md).
- Open when generic code takes any `fn` pointer and needs its address, or builds one from a raw pointer. [`std::ops::FnPtr` trait and the `Code` type](fn-ptr-trait-and-code-type.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
