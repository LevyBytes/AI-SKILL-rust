# Reference cycles and `Weak<T>`

- Open when building a cycle from `RefCell<Rc<List>>` to see how it arises. [Reference Cycles Can Leak Memory: two lists that point to each other](two-lists-that-point-to-each-other.md).
- Open when counts never reach zero, or printing a structure overflows the stack. [How a reference cycle leaks memory](how-a-reference-cycle-leaks-memory.md).
- Open when choosing between strong and weak references with `Rc::downgrade` and `upgrade`. [Preventing Reference Cycles Using `Weak<T>`](preventing-reference-cycles-using-weak-t.md).
- Open when a node should be shared by its parent and by a variable. [Creating a Tree Data Structure of nodes that own their children](creating-a-tree-data-structure.md).
- Open when each node should know its parent without owning it. [Adding a Reference from a Child to Its Parent: a parent field that holds a `Weak` reference](a-parent-field-that-holds-a-weak-reference.md).
- Open when `leaf.parent.borrow().upgrade()` gives `None` first and `Some` later. [Upgrading a `Weak` reference to reach the parent](upgrading-a-weak-reference-to-reach-the-parent.md).
- Open when following both counts as an inner scope ends. [Visualizing Changes to `strong_count` and `weak_count`](visualizing-strong-count-and-weak-count.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
