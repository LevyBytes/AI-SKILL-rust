# `std::rc::Rc` struct, with its methods and its trait implementations

- Open when reading the declaration and main documentation of `Rc`, a single-threaded reference-counting pointer. [`std::rc::Rc` struct](rc-struct.md).
- Open when a new shared pointer is created: from a value, pinned, self-referencing, collected, or in a custom allocator. [`Rc`: construction](construction/INDEX.md).
- Open when code needs mutable access to a shared value, or wants to move or map it out. [`Rc`: changing or taking the inner value](inner-value/INDEX.md).
- Open when a shared pointer is made from strings, boxes, vectors or arrays, or changes its type. [`Rc`: conversions](conversions/INDEX.md).
- Open when a shared pointer becomes a raw pointer or comes back from one, or its count is changed by hand. [`Rc`: raw pointers](raw-pointers/INDEX.md).
- Open when shared memory is allocated first and filled later, for one value or a slice. [`Rc`: uninitialized and zeroed memory](uninitialized-memory/INDEX.md).
- Open when a reference to a shared value should not keep that value alive. [`Rc`: `downgrade`](downgrade.md).
- Open when code asks how many owners and weak references an allocation has. [`Rc`: counting pointers with `strong_count` and `weak_count`](strong-count-and-weak-count.md).
- Open when two pointers should be compared by identity, not by the values they hold. [`Rc`: `ptr_eq`](ptr-eq.md).
- Open when it matters when the inner value is dropped as owners go out of scope. [`Rc`: what `Drop` does](impl-drop.md).
- Open when a second pointer to the same allocation is needed, without copying the value. [`Rc`: another owner with `Clone`](impl-clone.md).
- Open when two shared pointers are compared with `==`, which looks at the inner values. [`Rc`: equality with `PartialEq`](impl-partial-eq.md).
- Open when two shared pointers are compared by the order of their inner values. [`Rc`: `partial_cmp`, `<`, `<=`, `>` and `>=` with `PartialOrd`](impl-partial-ord.md).
- Open when shared pointers are sorted or used as ordered keys, by their inner values. [`Rc`: total ordering with `Ord`](impl-ord.md).
- Open when a bound or conversion depends on whether `Rc` implements a trait such as `Send`, `CoerceUnsized`, `Borrow`, `Hash` or `Unpin`. [Traits implemented by `Rc`](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
