# `std::ops::Drop` trait

- Open when a type must release a resource such as memory, a file or a socket when it goes out of scope. [`std::ops::Drop` trait](drop-trait.md).
- Open when the destructor body is written, a panic in it matters, or an explicit call gives error E0040. [`Drop`: the `drop` method, and why it cannot be called directly](drop-method-and-explicit-calls.md).
- Open when it matters which field or local is released first. [`Drop`: drop order of fields and variables](drop-order.md).
- Open when the compiler rejects a type that has both traits. [`Drop`: exclusive with `Copy`](copy-and-drop-are-exclusive.md).
- Open when an error says a borrowed value does not live long enough while its container is dropped, or drop check rules matter for generic types. [`Drop`: how destructors interact with the borrow checker](drop-check.md).
- Open when a pinned type's destructor needs `self: Pin<&mut Self>`. [`Drop`: `pin_drop`](pin-drop.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
