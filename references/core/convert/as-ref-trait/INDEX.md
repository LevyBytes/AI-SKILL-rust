# `std::convert::AsRef` trait

- Open when a parameter should accept both `&str` and `String`, or any type that converts cheaply to `&T`. [`std::convert::AsRef` trait and its `as_ref` method](as-ref-trait-and-method.md).
- Open when choosing between the two traits, or lending a single field of a struct. [`AsRef`: how it differs from `Borrow`](relation-to-borrow.md).
- Open when `as_ref()` behaves differently on `Box`, or a type that implements `Deref` should forward it. [`AsRef`: references, smart pointers and forwarding implementations](blanket-implementations-for-references.md).
- Open when passing a value where `AsRef` of its own type is required does not compile. [`AsRef`: why `AsRef<T> for T` is missing](reflexivity.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
