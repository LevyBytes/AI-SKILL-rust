# `std::sync` part of `alloc`: `Arc`, `Weak` and `UniqueArc`

- Open when calling a method of `Arc`, sharing a value between threads, or choosing between `Arc` and `Rc`. [`std::sync::Arc` struct, with its methods and its trait implementations](arc-struct/INDEX.md).
- Open when working with `Weak`, a version of `Arc` that holds a non-owning reference to the managed allocation. [`std::sync::Weak` struct, with its methods and its trait implementations](weak-struct/INDEX.md).
- Open when working with `UniqueArc`, a uniquely owned `Arc`. [`std::sync::UniqueArc` struct, with its methods and its trait implementations](unique-arc-struct/INDEX.md).
- Open when `Arc` is missing on a target, or its use should depend on `target_has_atomic`. [`alloc::sync` module and platforms without atomic pointers](sync-module.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
