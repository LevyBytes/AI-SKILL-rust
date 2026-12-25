# `std::option` module

- Open when a value may be absent, as in a return value, struct field or argument, and pattern matching should handle both cases. [`std::option` module: what `Option` is used for](option-module.md).
- Open when the right method for a task is not known and a grouped list of them helps. [`Option` method overview: querying, references, extracting and transforming](method-overview.md).
- Open when a particular method or trait of `Option` is needed. [`std::option::Option` enum: every method and trait](option-enum/INDEX.md).
- Open when a pointer such as `Box<T>` may point to nothing. [`Option`: optional pointers instead of null](nullable-pointers.md).
- Open when a function should return `None` early without nested `match` blocks. [`Option`: the `?` operator](question-mark-operator.md).
- Open when unsafe or FFI code relies on `Option<&T>`, `Option<Box<T>>` or another listed type having the size of its contents. [`Option`: size and ABI guarantees](representation.md).
- Open when two optional values are combined and the result for each mix of `Some` and `None` must be known. [`Option`: truth tables of `and`, `or`, `xor`, `and_then` and `or_else`](boolean-operators.md).
- Open when optional values are compared or sorted and the place of `None` matters. [`Option`: comparison operators and `PartialOrd`](comparison-operators-and-partial-ord.md).
- Open when an optional item should be chained, extended or conditionally inserted in an iterator pipeline. [`Option`: using it as an iterator](iterating-over-option.md).
- Open when an iterator of optional values should become one optional collection or number. [`Option`: collecting, summing and multiplying iterators of options](collecting-into-option.md).
- Open when choosing among `insert`, `get_or_insert`, `take` and `replace` for a slot that is held by `&mut`. [`Option`: which method modifies an option in place](modifying-in-place.md).
- Open when sample code is wanted for `if let`, `match` or starting a search loop with `None`. [`Option`: pattern matching examples](pattern-matching-examples.md).
- Open when the type returned by iterating over an optional value must be named in a field or signature. [`std::option`: iterator structs `Iter`, `IterMut` and `IntoIter`](iter-iter-mut-and-into-iter-structs.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
