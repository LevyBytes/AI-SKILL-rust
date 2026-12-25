# Smart Pointers

- Open when asking what `Box<T>`, `Rc<T>` and `RefCell<T>` add to a plain pointer. [Smart Pointers compared with references](what-smart-pointers-are.md).
- Open when putting a value on the heap or giving a recursive type a known size. [`Box<T>` and recursive types](box/INDEX.md).
- Open when a custom pointer should work with `*`, or asking how `&String` becomes `&str`. [The `Deref` trait and deref coercion](deref/INDEX.md).
- Open when running cleanup code when a value goes away, or earlier. [The `Drop` trait](drop/INDEX.md).
- Open when several parts of a single-threaded program should own the same value. [`Rc<T>`](rc/INDEX.md).
- Open when data must change behind an immutable reference, or a program panics with already borrowed. [`RefCell<T>` and interior mutability](refcell/INDEX.md).
- Open when memory leaks through `Rc<T>`, or children should point back to their parent. [Reference cycles and `Weak<T>`](reference-cycles/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
