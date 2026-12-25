# Ownership Based Resource Management (OBRM)

- Open when asking why Rust has no move, copy or default constructors as C++ does. [The Perils Of Ownership Based Resource Management (OBRM): Constructors](constructors.md).
- Open when asking what happens to the fields after `drop` returns. [Destructors: the `Drop` trait and recursive drop](the-drop-trait-and-recursive-drop.md).
- Open when a destructor frees a box that would then be dropped again, and wrapping the field in an `Option` prevents it. [Preventing a double free in a destructor](preventing-a-double-free-in-a-destructor.md).
- Open when unsafe code relies on a destructor running, which safe code may prevent. [Leaking and `mem::forget`](leaking.md).
- Open when a forgotten draining iterator would leave moved-out elements in a vector. [Leaking: `Drain`](leaking-drain.md).
- Open when forgotten clones could overflow a reference count. [Leaking: `Rc`](leaking-rc.md).
- Open when asking why an old scoped thread API was removed as unsound. [Leaking: `thread::scoped::JoinGuard`](thread-scoped-join-guard.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
