# `std::thread::LocalKey` struct

- Open when each thread needs its own copy of a global value, or asking when a `thread_local!` value is created, dropped and mutable. [`std::thread::LocalKey`: thread-local storage, initialization, destruction and shared access](local-key-struct.md).
- Open when a thread-local value is not dropped on the main thread, at process exit on Windows or in an unloaded library. [`std::thread::LocalKey`: example and when destructors do not run](examples-and-destructors-that-do-not-run.md).
- Open when reading a thread-local value of any type in a closure, or when access during destruction must not panic. [`LocalKey`: `with` and `try_with`](with-and-try-with.md).
- Open when a thread-local counter or flag in a `Cell` is copied out or assigned without a closure. [`LocalKey<Cell<T>>`: `get` and `set`](cell-get-and-set.md).
- Open when moving the value out of a thread-local `Cell` and leaving a default or new one behind. [`LocalKey<Cell<T>>`: `take` and `replace`](cell-take-and-replace.md).
- Open when incrementing or otherwise recomputing a thread-local `Cell` from its old value. [`LocalKey<Cell<T>>`: `update`](cell-update.md).
- Open when reading or changing a thread-local collection in a `RefCell`, or when that access panics as already borrowed. [`LocalKey<RefCell<T>>`: `with_borrow` and `with_borrow_mut`](ref-cell-with-borrow-and-with-borrow-mut.md).
- Open when assigning a thread-local `RefCell` without running its initializer first. [`LocalKey<RefCell<T>>`: `set`](ref-cell-set.md).
- Open when moving a collection out of a thread-local `RefCell` and leaving an empty or new one behind. [`LocalKey<RefCell<T>>`: `take` and `replace`](ref-cell-take-and-replace.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
