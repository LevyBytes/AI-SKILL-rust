# Primitive type `reference`: `&T` and `&mut T`

- Open when asking how a reference relates to a pointer, when it coerces, or how to compare addresses instead of values. [Primitive type `reference`: borrowing, lifetimes and comparison](reference-type.md).
- Open when a bound needs a trait for a reference, or when asking why `&T` is `Copy` and `&mut T` is not. [Primitive type `reference`: which traits `&T` and `&mut T` implement](trait-implementations.md).
- Open when asking what unsafe code may assume about a reference it receives, or must guarantee about one it passes on. [Primitive type `reference`: safety invariants](safety.md).
- Open when projecting a pinned struct to a pinned field in unsafe code. [`Pin<&T>` and `Pin<&mut T>`: `map_unchecked` and `map_unchecked_mut`](map-unchecked-and-map-unchecked-mut-on-pin.md).
- Open when getting a plain shared reference out of a pin with the full lifetime, which `Deref` does not give. [`Pin<&T>`: `get_ref`](get-ref-on-pin.md).
- Open when turning a pinned mutable reference into a pinned shared one. [`Pin<&mut T>`: `into_ref`](into-ref-on-pin.md).
- Open when getting `&mut T` out of a pin, safely for `Unpin` types or with a promise not to move the value. [`Pin<&mut T>`: `get_mut` and `get_unchecked_mut`](get-mut-and-get-unchecked-mut-on-pin.md).
- Open when pinning a value that is borrowed for the whole program. [`Pin<&'static T>`: `static_ref` and `static_mut`](static-ref-and-static-mut-on-pin.md).
- Open when building a pointer that is never null from a borrow, without unsafe code. [`reference`: `From<&T>` and `From<&mut T>` for `NonNull<T>`](from-references-for-non-null.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
