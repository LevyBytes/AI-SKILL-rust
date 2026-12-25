# LLDB internals: plugins, Rust support and `TypeSystemClang`

## LLDB internals

LLDB's debug info processing relies on a set of extensible interfaces largely defined in
[lldb/src/Plugins](https://github.com/llvm/llvm-project/tree/main/lldb/source/Plugins).
These are meant to allow third-party compiler developers to add
language support that is loaded at run-time by LLDB, but at time of writing (Nov 2025) the public
API has not been settled on, so plugins exist either in LLDB itself or in standalone forks of LLDB.

Typically, language support will be written as a pipeline of these plugins: `*ASTParser` ->
`TypeSystem` -> `ExpressionParser`/`Language`.

Here are some existing implementations of LLDB's plugin API:

* [Apple's fork with support for Swift](https://github.com/swiftlang/llvm-project)
* [CodeLLDB's former fork with support for Rust](https://archive.softwareheritage.org/browse/origin/directory/?branch=refs/heads/codelldb/16.x&origin_url=https://github.com/vadimcn/llvm-project&path=lldb/source/Plugins/TypeSystem/Rust&timestamp=2023-09-11T04:55:10Z)
* [A work in progress reimplementation of Rust support](https://github.com/Walnut356/llvm-project/tree/lldbrust/19.x)
* [A Rust expression parser plugin](https://github.com/tromey/lldb/tree/a0fc10ce0dacb3038b7302fff9f6cb8cb34b37c6/source/Plugins/ExpressionParser/Rust).
This was written before the `TypeSystem` API was created.
Due to the freeform nature of expression parsing, the
underlyng lexing, parsing, function calling, etc. should still offer valuable insights.

## Rust support and TypeSystemClang

As mentioned in the debug info overview, LLDB has partial Rust support.
To further clarify,
Rust uses the plugin-pipeline that was built for C/C++
(though it contains some helpers for Rust enum types),
which relies directly on the `clang` compiler's representation of types.
This imposes heavy restrictions on how much we can change
when LLDB's output doesn't match what we want.
Some workarounds can help, but at the end of the day,
Rust's needs are secondary compared to making sure
C and C++ compilation and debugging work correctly.

LLDB is receptive to adding a `TypeSystemRust`, but it is a massive undertaking.
This section serves to not only document how we currently interact with [`TypeSystemClang`](https://github.com/llvm/llvm-project/tree/main/lldb/source/Plugins/TypeSystem/Clang),
but also as light guidance on implementing a `TypeSystemRust` in the future.

It is worth noting that a `TypeSystem` directly interacting with the target language's compiler is
the intention, but it is not a requirement.
One can create all the necessary supporting types within their plugin implementation.

> Note: LLDB's documentation, including comments in the source code, is pretty sparse. Trying to
> understand how language support works by reading `TypeSystemClang`'s implementation is somewhat
> difficult due to the added requirement of understanding the `clang` compiler's internals. It is
> recommended to look at the 2 `TypeSystemRust` implementations listed above, as they are written
> "from scratch" without leveraging a compiler's type representation. They are relatively close to
> the minimum necessary to implement language support.

Source: [`lldb-internals`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/debuginfo/lldb-internals.md).
