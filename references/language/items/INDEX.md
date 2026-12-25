# Items

- Open when asking which declarations count as items, or whether they may sit inside a function body. [Items: the kinds of items and where they can be declared](items.md).
- Open when declaring an inline or file module, or when checking which attributes have an effect on it. [Modules: `mod` declarations and attributes on modules](modules.md).
- Open when `mod name;` does not find its file, or when choosing between `name.rs` and `name/mod.rs`. [Module source filenames and the `path` attribute](module-files-and-the-path-attribute.md).
- Open when a crate must be linked, renamed or imported for its macros without a `use` path. [Extern crate declarations, `extern crate self` and the `no_link` attribute](extern-crate-and-no-link.md).
- Open when a `use` line is refused or imports the wrong name: braces, `self`, globs, `as` renames, `pub use` and restrictions. [Use declarations](use-declarations/INDEX.md).
- Open when a `fn` signature or its qualifiers are in question: parameters, generics, `const`, `async`, `extern "C"`, unwinding, or a definition that ends in `...`. [Functions](functions/INDEX.md).
- Open when writing `type Name = ...;`, or when an alias of a tuple struct cannot be used as a constructor. [Type aliases](type-aliases.md).
- Open when declaring a `struct` and the form of its fields or its constructor is in question. [Structs: field, tuple and unit-like structs](structs.md).
- Open when declaring an `enum`, giving its variants numbers, or reading a discriminant with `as` or `mem::discriminant`. [Enumerations](enumerations/INDEX.md).
- Open when declaring a `union`, or when reading, writing, borrowing or matching its fields needs `unsafe`. [Unions](unions/INDEX.md).
- Open when declaring `const NAME: Type = ...;` or `const _`, and its evaluation, destructor or missing name matters. [Constant items](constant-items/INDEX.md).
- Open when declaring a `static` or `static mut`, using one inside generic code, or choosing between it and a `const`. [Static items](static-items/INDEX.md).
- Open when defining a trait with bounds, supertraits or generics, or when asking why it is not dyn compatible. [Traits](traits/INDEX.md).
- Open when an `impl` block is refused, such as by the orphan rule, by overlapping implementations or by an unconstrained type parameter. [Implementations](implementations/INDEX.md).
- Open when calling C or other foreign code: `unsafe extern "C" { ... }`, ABI strings, `#[link]`, `link_name`, `raw-dylib` and variadic functions. [External blocks](external-blocks/INDEX.md).
- Open when declaring `<'a, T, const N: usize>`, passing const arguments, or writing a `where` clause on an item. [Generic parameters](generic-parameters/INDEX.md).
- Open when a trait or `impl` block holds methods, a `self` receiver, `type Item` or `const NAME`, including generic associated types (GATs). [Associated items](associated-items/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
