# The Rust Reference

[Area overview](README.md).

- Open when asking how source text is split into tokens: keywords, identifiers, comments, literals, lifetimes, punctuation and reserved prefixes. [Lexical structure](lexical-structure/INDEX.md).
- Open when writing or calling a macro: `macro_rules!` matchers, repetitions, fragment specifiers, scope and `$crate`, or procedural macros with `proc_macro`. [Macros](macros/INDEX.md).
- Open when code depends on how one source file becomes a crate, or where inner attributes for the whole crate belong. [Crates and source files: compilation units, root module and crate attributes](crates-and-source-files.md).
- Open when code should exist only for some platforms, features or builds: `#[cfg(...)]`, `cfg_attr`, `cfg!`, `cfg_select!` and options such as `target_os`. [Conditional compilation](conditional-compilation/INDEX.md).
- Open when declaring something at module level and its syntax or rules are in question: `mod`, `use`, `fn`, `struct`, `enum`, `union`, `const`, `static`, `trait`, `impl` or `extern`. [Items](items/INDEX.md).
- Open when a `#[...]` or `#![...]` line is in question: which built-in attribute does something, its accepted arguments, and where it may stand, as with `derive`, `inline`, `must_use` or `non_exhaustive`. [Attributes](attributes/INDEX.md).
- Open when code inside a function body is in question: how an operator, call, block, loop, `if`, `match`, `let` or `;` is evaluated and which type it has. [Statements and expressions](statements-and-expressions/INDEX.md).
- Open when a pattern in `match`, `let` or a parameter is refused or binds in an unexpected way: `ref`, `@`, `..`, ranges, slices, or-patterns, refutability and binding modes. [Patterns](patterns/INDEX.md).
- Open when a type, its memory layout, a bound, a coercion, variance, an elided lifetime or the moment a value is dropped is in question. [Type system](type-system/INDEX.md).
- Open when a standard library type or trait has rules built into the compiler: `Box`, `Pin`, `UnsafeCell`, `PhantomData`, `Drop`, `Copy`, `Send`, `Sync`, `Deref` or `Sized`. [Special types and traits](special-types-and-traits/INDEX.md).
- Open when the compiler cannot find a name, finds the wrong one, or calls it private: namespaces, scopes, preludes, paths, name resolution and visibility. [Names](names/INDEX.md).
- Open when unsafe code reasons about what a byte in memory can hold, such as uninitialized data or pointer provenance. [Memory model: bytes, initialization and provenance](memory-model.md).
- Open when it matters where a value is stored, whether a local is initialized, or whether a binding can be changed without `mut`. [Memory allocation and lifetime, and variables: static items, the heap and stack frames](memory-allocation-and-variables.md).
- Open when a program panics or must handle it: `unwind` or `abort`, `#[panic_handler]`, and unwinding across foreign functions. [Panic](panic/INDEX.md).
- Open when choosing the `--crate-type` of a library or working out in which form the compiler looks for a dependency. [Linkage: crate types such as `bin`, `rlib`, `dylib`, `staticlib` and `cdylib`](crate-types-and-linkage.md).
- Open when a binary should link the C library statically, for example on musl or MSVC, or when a build script must detect that choice. [Static and dynamic C runtimes: the `crt-static` target feature](static-and-dynamic-c-runtimes.md).
- Open when Rust and C or C++ code end up in one binary and the linker or the panic strategy of each part must be chosen. [Mixed Rust and foreign codebases: linking and prohibited unwinding](mixed-rust-and-foreign-codebases.md).
- Open when writing or reviewing `asm!`, `naked_asm!` or `global_asm!`: operands, register classes, clobbers, options, directives and the rules that avoid undefined behavior. [Inline assembly](inline-assembly/INDEX.md).
- Open when writing or reviewing `unsafe` code: which operations need the keyword, and what counts as undefined behavior. [Unsafety](unsafety/INDEX.md).
- Open when the compiler says that something is not allowed in a constant, or when asking what a `const fn`, `const` item or array length may compute at compile time. [Constant evaluation](constant-evaluation/INDEX.md).
- Open when the symbol name, the object file section or the removal of a function or static is in question: `no_mangle`, `export_name`, `link_section` or `used`. [Application binary interface (ABI): symbols and sections](application-binary-interface/INDEX.md).
- Open when `main` returns a value, is imported from elsewhere, or must be left out of an executable. [Main functions: allowed signatures, `Termination` and the `no_main` attribute](main-functions-and-no-main.md).
- Open when naming a crate from its source code or checking which characters a crate name may contain. [The `crate_name` attribute](the-crate-name-attribute.md).
- Open when a program should allocate through its own `GlobalAlloc` type, and it matters where that static may stand and how often. [The Rust runtime: the `global_allocator` attribute](the-global-allocator-attribute.md).
- Open when a Windows program should start without a console window. [The `windows_subsystem` attribute](the-windows-subsystem-attribute.md).
- Open when a complete grammar rule, the name of an unknown symbol, a formal rule for `macro_rules` matchers or a short definition of a term is needed. [Appendices: grammar summary, syntax index, macro follow sets and glossary](appendices/INDEX.md).
- Open when a grammar rule in the Reference uses symbols such as `?`, `*`, `a..=b`, `^` or `~` and their meaning is needed. [Notation: how to read the grammar blocks of the Reference](notation.md).
- Open when asking which release the text describes, what is left to other books, or how to report an error in it. [About the Reference: its scope, Rust releases and contributing](about-the-reference.md).
- Open when reading marks such as `r[...]`, warnings, edition notes or hidden example lines in the language rules. [How to use this book: chapters, notes and rule identifiers](how-to-use-this-book.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
