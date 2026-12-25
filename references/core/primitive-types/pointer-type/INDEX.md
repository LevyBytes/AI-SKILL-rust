# Primitive type `pointer`: `*const T` and `*mut T`

- Open when testing a raw pointer for null or turning it into a shared or mutable reference. [`pointer`: null checks and references from pointers](null-and-references/INDEX.md).
- Open when changing the pointee type, the constness, the initialization state or the metadata of a raw pointer. [`pointer`: casting to other pointer types](casting/INDEX.md).
- Open when moving a raw pointer by elements or bytes, or measuring the distance between two pointers. [`pointer`: arithmetic and distances](arithmetic/INDEX.md).
- Open when moving values through a raw pointer: plain, unaligned or volatile access, bulk copies, swaps and dropping in place. [`pointer`: reading, writing and copying memory](reading-and-writing/INDEX.md).
- Open when building, measuring, indexing or splitting a raw slice, or converting between pointers to elements, slices and arrays. [`pointer`: raw slices `*const [T]` and pointers to arrays](raw-slices-and-arrays/INDEX.md).
- Open when testing raw pointers for equality or order, at run time or in a `const` context. [`pointer`: comparing pointers](comparison/INDEX.md).
- Open when reading or changing the address of a pointer, storing tag bits in it, or checking and fixing its alignment. [`pointer`: address, provenance and alignment](address-and-alignment/INDEX.md).
- Open when asking when a raw pointer may be read or written, or why `*ptr = data` drops the old value. [Primitive type `pointer`: validity, storing and null](pointer-type.md).
- Open when getting a pointer from a reference, a `Box`, a packed field or C, or when a pointer must be freed again. [Primitive type `pointer`: common ways to create raw pointers](common-ways-to-create-raw-pointers.md).
- Open when a derived or generic `Default` needs a value for a field of type `*const T` or `*mut T`. [`pointer`: `Default` is a null pointer](impl-default.md).
- Open when wrapping a raw pointer in an atomic for sharing between threads. [`pointer`: `From<*mut T>` for `AtomicPtr<T>`](impl-from-mut-pointer-for-atomic-ptr.md).
- Open when asking why a type with a raw pointer is not `Send` or `Sync`, or which traits `*const T` and `*mut T` implement. [Traits implemented by `pointer`: coercion, comparison, marker and formatting](coercion-marker-and-formatting-impls.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
