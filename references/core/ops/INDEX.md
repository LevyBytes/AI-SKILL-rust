# `std::ops` module: operators, `Drop`, `Deref`, closures and ranges

- Open when learning what an operator trait should look like, or that `=`, `&&` and `||` have none. [`std::ops` module: which operators can be overloaded](ops-module.md).
- Open when a first complete example of operator overloading is wanted. [`std::ops`: overloading `+` and `-` for a `Point` struct](example-point-with-add-and-sub.md).
- Open when `+`, `-`, `*`, `/`, `%`, unary minus or their assignment forms should work on a custom type. [Overloading arithmetic operators](arithmetic-operators/INDEX.md).
- Open when `&`, `|`, `^`, `!`, `<<`, `>>` or their assignment forms should work on a custom type. [Overloading bitwise and shift operators](bitwise-operators/INDEX.md).
- Open when `container[index]` should read an element of a custom type. [`std::ops::Index` trait](index-trait.md).
- Open when `container[index] = value` or a mutable borrow by index should work on a custom type. [`std::ops::IndexMut` trait](index-mut-trait.md).
- Open when a smart pointer should act like the value it points to, through `*v`, coercion or method calls. [Dereferencing: `Deref`, `DerefMut` and `Receiver`](deref-trait/INDEX.md).
- Open when implementing, calling or bounding on `Drop`: custom code within the destructor. [`std::ops::Drop` trait](drop-trait/INDEX.md).
- Open when a parameter, field or return value is a closure or function and the right call trait must be chosen. [Closure and function pointer traits](closure-traits/INDEX.md).
- Open when `a..b`, `a..=b`, `..` or another range expression is stored, passed as a bound or used for slicing. [Range types and range bound traits](ranges/INDEX.md).
- Open when an operation should stop early, or `?` should work on a custom type. [`ControlFlow`, `Try` and the `?` operator](early-return/INDEX.md).
- Open when code creates, resumes or implements coroutines that yield values. [Coroutines: `Coroutine` and `CoroutineState`](coroutine-trait/INDEX.md).
- Open when a smart pointer to a sized type should convert to one that points to `dyn Trait` or a slice. [`std::ops::CoerceUnsized` trait](coerce-unsized-trait.md).
- Open when a method with `self: CustomPointer<Self>` must stay callable on trait objects. [`std::ops::DispatchFromDyn` trait](dispatch-from-dyn-trait.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
