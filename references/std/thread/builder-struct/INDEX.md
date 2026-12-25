# `std::thread::Builder` struct, with its methods

- Open when reading the declaration and main documentation of `Builder`: thread factory, which can be used in order to configure the properties of a new thread. [`std::thread::Builder` struct](builder-struct.md).
- Open when a new thread needs a name for panic messages, a larger stack, or must not inherit spawn hooks. [`Builder`: configuring a thread with `new`, `name`, `stack_size` and `no_hooks`](new-name-stack-size-and-no-hooks.md).
- Open when `Builder` code must spawn a new thread by taking ownership of the `Builder`, and return an `io::Result`. [`Builder`: `spawn`](spawn.md).
- Open when `Builder` code must spawn a new thread without any lifetime restrictions by taking ownership of the `Builder`. [`Builder`: `spawn_unchecked`](spawn-unchecked.md).
- Open when `Builder` code must spawn a new scoped thread using the settings set through this `Builder`. [`Builder`: `spawn_scoped`](spawn-scoped.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
