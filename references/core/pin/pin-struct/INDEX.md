# `std::pin::Pin` struct and its methods

- Open when reading the declaration, or checking whether a pinned pointer has the same representation as the pointer inside. [`std::pin::Pin` struct, its layout and ABI](pin-struct.md).
- Open when `poll` demands a pinned `self` and it is unclear whether `Pin::new` is enough. [`Pin`: pinning values, and the simple case of `Unpin` types](pinning-values-and-unpin-types.md).
- Open when a value that is not `Unpin`, such as an async block, must be pinned before it is polled. [`Pin`: pinning in a `Box` or on the stack with `pin!`](pinning-in-a-box-or-on-the-stack.md).
- Open when a pointer to an `Unpin` value is wrapped or unwrapped in safe code. [`Pin`: `new` and `into_inner`](new-and-into-inner.md).
- Open when unsafe code promises that a pointer's target will never move again. [`Pin`: `new_unchecked` and its safety contract](new-unchecked.md).
- Open when a moved capture is pinned inside a closure, which could itself be moved between calls. [`Pin::new_unchecked`: pinning variables captured by a closure](new-unchecked-in-closures.md).
- Open when a pinned pointer is needed more than once, or a `Pin<Box<T>>` must become `Pin<&mut T>` or `Pin<&T>`. [`Pin`: reborrowing with `as_ref`, `as_mut`, `as_deref_mut` and `into_ref`](as-ref-as-mut-as-deref-mut-and-into-ref.md).
- Open when a pinned slot gets a new value in place and the old one is dropped. [`Pin`: `set`](set.md).
- Open when unsafe code needs the pointer back although its target must stay where it is. [`Pin`: `into_inner_unchecked`](into-inner-unchecked.md).
- Open when a pinned struct should give out a pinned reference to one of its fields. [`Pin`: projecting to a field with `map_unchecked` and `map_unchecked_mut`](map-unchecked-and-map-unchecked-mut.md).
- Open when a plain reference to the pinned value is wanted, safely or by promising not to move it. [`Pin`: `get_ref`, `get_mut` and `get_unchecked_mut`](get-ref-get-mut-and-get-unchecked-mut.md).
- Open when a `&'static` or `&'static mut` reference should be used as a pinned one. [`Pin`: `static_ref` and `static_mut`](static-ref-and-static-mut.md).
- Open when assigning through a pin fails to compile, or a bound on a pinned pointer must be checked. [Traits implemented by `Pin`, with its `DerefMut` rule](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
