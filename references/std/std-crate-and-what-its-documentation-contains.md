# `std` crate: purpose and what its documentation contains

### The Rust Standard Library

The Rust Standard Library is the foundation of portable Rust software, a
set of minimal and battle-tested shared abstractions for the [broader Rust
ecosystem](https://crates.io). It offers core types, like [`Vec<T>`](../alloc/vec/vec-struct/vec-struct.md) and
[`Option<T>`](../core/option/option-enum/option-enum.md), library-defined operations on language
primitives, standard macros, [I/O](io/readers-and-writers.md) and
[multithreading](thread/the-threading-model.md), among [many other things](#what-is-in-the-standard-library-documentation).

`std` is available to all Rust crates by default. Therefore, the
standard library can be accessed in [`use`](../book/packages-crates-and-modules/the-module-system.md) statements through the path
`std`, as in [`use std::env`](env/env-module.md).

## What is in the standard library documentation?

First of all, The Rust Standard Library is divided into a number of focused
modules, all listed further down this page. These modules are
the bedrock upon which all of Rust is forged, and they have mighty names
like [`std::slice`](../alloc/slice/slice-module.md) and [`std::cmp`](../core/cmp/cmp-module.md). Modules' documentation typically
includes an overview of the module along with examples, and are a smart
place to start familiarizing yourself with the library.

Second, implicit methods on [primitive types](../book/common-programming-concepts/data-types/type-annotations-and-scalar-types.md) are documented here. This can
be a source of confusion for two reasons:

1. While primitives are implemented by the compiler, the standard library
   implements methods directly on the primitive types (and it is the only
   library that does so), which are documented in the section on
   primitives.
2. The standard library exports many modules *with the same name as
   primitive types*. These define additional items related to the primitive
   type, but not the all-important methods.

So for example there is a [page for the primitive type
`char`](../core/primitive-types/char-type/char-type.md) that lists all the methods that can be called on
characters (very useful), and there is a [page for the module
`std::char`](../core/char/char-module.md) that documents iterator and error types created by these methods
(rarely useful).

Note the documentation for the primitives [`str`](../core/primitive-types/str-type/str-type.md) and [`[T]`](../core/primitive-types/slice-type/slice-type.md) (also
called 'slice'). Many method calls on [`String`](../alloc/string/string-struct/string-struct.md) and [`Vec<T>`](../alloc/vec/vec-struct/vec-struct.md) are actually
calls to methods on [`str`](../core/primitive-types/str-type/str-type.md) and [`[T]`](../core/primitive-types/slice-type/slice-type.md) respectively, via [deref
coercions](../book/smart-pointers/deref/calling-a-and-str-function-with-a-and-my-box.md).

Third, the standard library defines [The Rust Prelude](prelude-module.md), a small collection
of items - mostly traits - that are imported into every module of every
crate. The traits in the prelude are pervasive, making the prelude
documentation a good entry point to learning about the library.

And finally, the standard library exports a number of standard macros, and
lists them on this page (technically, not all of the standard
macros are defined by the standard library - some are defined by the
compiler - but they are documented here the same). Like the prelude, the
standard macros are imported by default into all crates.

Source: [`std`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/lib.rs).
