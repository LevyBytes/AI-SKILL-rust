# LLDB internals: expression parsing and `Language` plugins

## Expression parsing

The `TypeSystem` is typically written to have a counterpart that can handle expression parsing.
It requires implementing a few extra functions in the `TypeSystem` interface.
The bulk of the expression parsing code should live in [lldb/source/Plugins/ExpressionParser](https://github.com/llvm/llvm-project/tree/main/lldb/source/Plugins/ExpressionParser).

There isn't too much of note about the parser.
It requires implementing a simple interpreter that can handle (possibly simplified) Rust syntax.
They operate on `lldb::ValueObject`s, which are the objects that underpin `SBValue`.

## Language

The [`Language` plugins](https://github.com/llvm/llvm-project/tree/main/lldb/source/Plugins/Language) are the C++ equivalent to the Python visualizer scripts.
They operate on `SBValue` objects for the same purpose:
creating synthetic children and pretty-printing.
The [CPlusPlusLanguage's implementations](https://github.com/llvm/llvm-project/tree/main/lldb/source/Plugins/Language/CPlusPlus) for the LibCxx types are great resources to
learn how visualizers should be written.

These plugins can access LLDB's private internals (including the underlying `TypeSystem`), so
synthetic/summary providers written as a `Language` plugin can provide higher quality output than
their python equivalent.

While debug node parsing, type systems, and expression parsing are all closely tied to eachother,
the `Language` plugin is encapsulated more and thus can be written "standalone" for any language
that an existing type system supports.
Due to the lower barrier of entry, a `RustLanguage` plugin
may be a good stepping stone towards full language support in LLDB.

## Visualizers

WIP

Source: [`lldb-internals`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/debuginfo/lldb-internals.md#expression-parsing).
