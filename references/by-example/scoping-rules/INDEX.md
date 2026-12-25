# Scoping rules: ownership, borrowing and lifetimes

Scopes play an important part in ownership, borrowing, and lifetimes.
That is, they indicate to the compiler when borrows are valid, when
resources can be freed, and when variables are created or destroyed.

- Open when checking with Valgrind that a program does not leak, or meeting destructors. [RAII: resources freed at the end of a scope](raii.md).
- Open when a `Box` passed to a function can no longer be used by the caller. [Ownership and moves](ownership-and-moves.md).
- Open when an immutable box should become mutable in its new owner. [Mutability changed by a move](mutability.md).
- Open when one field of a struct is moved out and the other is only borrowed with `ref`. [Partial moves](partial-moves.md).
- Open when a box should be lent to one function and then given away to another. [Borrowing with `&T`](borrowing.md).
- Open when a function should change a borrowed value, or an immutable value cannot be borrowed as mutable. [Mutability of references: `&mut T` and `&T`](mutable-references.md).
- Open when several `&T` borrows and one `&mut T` meet, and asking when the original may be borrowed again. [Aliasing of references](aliasing.md).
- Open when `let Point { x: ref ref_to_x, .. }` takes a reference inside a pattern. [The ref pattern](the-ref-pattern.md).
- Open when seeing with drawn lines how long a value and its borrows live. [Lifetimes compared with scopes](lifetimes.md).
- Open when writing `fn print_refs<'a, 'b>` and asking why `'a` cannot be satisfied by a local value. [Explicit annotation of lifetimes](explicit-annotation.md).
- Open when a signature returns one of its reference parameters, or a reference without any input. [Lifetimes in Functions](lifetimes-in-functions.md).
- Open when annotating `&'a self` and `&'a mut self` in an `impl` block. [Lifetimes in Methods](lifetimes-in-methods.md).
- Open when a type stores a reference, such as `struct Borrowed<'a>(&'a i32)`. [Lifetimes in Structs and enums](lifetimes-in-structs.md).
- Open when an `impl<'a> Default for Borrowed<'a>` is needed. [Lifetimes in Traits](lifetimes-in-traits.md).
- Open when a generic type holds a reference and every reference inside it must live as long. [Lifetime Bounds: `T: 'a`](lifetime-bounds.md).
- Open when two references of different length are compared, or `'a: 'b` is declared. [Coercion of lifetimes](lifetime-coercion.md).
- Open when making a reference that lasts for the whole program through a constant, a literal or `Box::leak`. [Static: the `'static` Reference lifetime](static-reference-lifetime.md).
- Open when `T: 'static` refuses a borrowed value but accepts an owned one. [`'static` as a Trait bound](static-trait-bound.md).
- Open when comparing a signature with and without the annotations the compiler adds. [Elision of lifetimes](elision.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).

Source: [`scope`](https://doc.rust-lang.org/1.100.1/rust-by-example/scope.html).
