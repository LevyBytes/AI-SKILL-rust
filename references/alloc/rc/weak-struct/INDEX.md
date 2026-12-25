# `std::rc::Weak` struct, with its methods and its trait implementations

- Open when reading the declaration and main documentation of `Weak`, a version of `Rc` that holds a non-owning reference to the managed allocation. [`std::rc::Weak` struct](weak-struct.md).
- Open when a weak field must exist before there is anything to point to, so `upgrade` gives `None`. [`std::rc::Weak`: a dangling pointer with `new`, `new_in` and `Default`, and its `allocator`](new-new-in-and-allocator.md).
- Open when a raw pointer that `into_raw` returned is turned back into a weak reference. [`std::rc::Weak`: taking back a raw pointer with `from_raw` and `from_raw_in`](from-raw-and-from-raw-in.md).
- Open when a weak reference is stored or passed as a plain pointer and keeps its place in the weak count. [`std::rc::Weak`: handing out a raw pointer with `into_raw` and `into_raw_with_allocator`](into-raw-and-into-raw-with-allocator.md).
- Open when code needs the address behind a weak pointer, valid only while strong references exist. [`std::rc::Weak`: `as_ptr`](as-ptr.md).
- Open when a weak pointer should be used, if the value is still alive. [`std::rc::Weak`: `upgrade`](upgrade.md).
- Open when code holding only a weak pointer asks how many owners and weak references remain. [`std::rc::Weak`: counting pointers with `strong_count` and `weak_count`](strong-count-and-weak-count.md).
- Open when two weak pointers should be compared by the allocation they point to, dangling ones included. [`std::rc::Weak`: `ptr_eq`](ptr-eq.md).
- Open when it matters what happens to the value and the count when a weak pointer goes away. [`std::rc::Weak`: what `Drop` does](impl-drop.md).
- Open when a second non-owning reference to the same allocation is needed. [`std::rc::Weak`: another weak pointer with `Clone`](impl-clone.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
