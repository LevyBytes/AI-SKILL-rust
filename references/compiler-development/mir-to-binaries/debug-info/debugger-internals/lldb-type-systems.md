# LLDB internals: type systems

The [`TypeSystem` interface](https://github.com/llvm/llvm-project/blob/main/lldb/include/lldb/Symbol/TypeSystem.h#L69) has 3 major purposes:

1. Act as the "sole authority" of a language's types.
   This allows the type system to be added to LLDB's "pool" of type systems.
   When an executable is loaded, the target language is determined, and
   the pool is queried to find a `TypeSystem` that claims it can handle the language.
   One can also use the `TypeSystem` to retrieve the backing `SymbolFile`,
   search for types, and synthesize basic types
   that might not exist in the debug info (e.g. primitives, arrays-of-`T`, pointers-to-`T`).
2. Manage the lifetimes of the `LangType`, `Decl`, and `DeclContext` objects
3. Customize the "defaults" of how those types appear and how they can be interacted with.

The first two functions are pretty straightforward so we will focus on the third.

Many of the functions in the `TypeSystem` interface will look familiar if you have worked with the
visualizer scripts.
These functions underpin `SBType` the `SBValue` functions with matching names.
For example, `TypeSystem::GetFormat` returns the default format for the type if no custom formatter
has been applied to it.

Of particular note are `GetIndexOfChildWithName` and `GetNumChildren`.
The `TypeSystem` versions of these functions operate on a *type*,
not a value like the `SBValue` versions.
The values returned from the `TypeSystem` functions
dictate what parts of the struct can be interacted with *at all* by the rest of LLDB.
If a field is ommitted, that field effectively no longer exists to LLDB.

Additionally, since they do not work with objects, there is no underlying memory to inspect or
interpret.
Essentially, this means these functions do not have the same purpose as their equivalent
`SyntheticProvider` functions.
There is no way to determine how many elements a `Vec` has or what address those elements live at.
It is also not possible to determine the value of the discriminant of a sum-type.

Ideally, the `TypeSystem` should expose types as they appear in the debug info with as few
alterations as possible.
LLDB's synthetics and frontend can handle making the type pretty.
If some piece of information is useless,
the Rust compiler should be altered to not output that debug info in the first place.

Source: [`lldb-internals`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/debuginfo/lldb-internals.md#type-systems).
