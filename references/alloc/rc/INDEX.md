# `std::rc` module: `Rc`, `Weak` and `UniqueRc`

- Open when one value needs several owners within a single thread, or must be changed although it is shared. [`std::rc` module](rc-module.md).
- Open when working with `Rc`, a single-threaded reference-counting pointer. [`std::rc::Rc` struct, with its methods and its trait implementations](rc-struct/INDEX.md).
- Open when working with `Weak`, a version of `Rc` that holds a non-owning reference to the managed allocation. [`std::rc::Weak` struct, with its methods and its trait implementations](weak-struct/INDEX.md).
- Open when working with `UniqueRc`, a uniquely owned `Rc`. [`std::rc::UniqueRc` struct, with its methods and its trait implementations](unique-rc-struct/INDEX.md).
- Open when choosing between `a.clone()` and `Rc::clone(&a)`, or checking that a clone copies only the pointer. [`std::rc`: cloning references with `Rc::clone`](cloning-references.md).
- Open when several values point to one parent, or parent and children should point to each other without a leak. [`std::rc`: sharing an owner with `Rc` and breaking a cycle with `Weak` and `RefCell`](sharing-and-cycle-examples.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
