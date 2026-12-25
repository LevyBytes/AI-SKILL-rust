# Dereferencing: `Deref`, `DerefMut` and `Receiver`

- Open when `*v` should reach the value inside a wrapper struct. [`std::ops::Deref` trait with `Target`, `deref` and an example](deref-trait-and-example.md).
- Open when `&T` is accepted where a reference to its target is expected, or methods of the target are called on the pointer. [`Deref`: deref coercion](deref-coercion.md).
- Open when deciding whether a wrapper should dereference to its content, or a dereference could panic. [`Deref` and `DerefMut`: when to implement them, and why they must not fail](when-to-implement-and-fallibility.md).
- Open when a smart pointer should allow `*v = x` and calls to `&mut self` methods of its target. [`std::ops::DerefMut` trait](deref-mut-trait.md).
- Open when the signature that hands out `&mut Target` is needed for an implementation. [`DerefMut`: the `deref_mut` method](deref-mut-method.md).
- Open when deref patterns match through a type whose dereference must have no side effects. [`std::ops::DerefPure` marker trait](deref-pure-trait.md).
- Open when a method should take `self: MyPointer<Self>`, including pointers that cannot implement `Deref`. [`std::ops::Receiver` trait](receiver-trait.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
