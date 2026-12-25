# LLDB internals: DWARF vs PDB and debug node parsing

## DWARF vs PDB

LLDB is unique in being able to handle both DWARF and PDB debug information.
This does come with some added complexity.
To complicate matters further, PDB support is split between `dia`, which
relies on the `msdia140.dll` library distributed with Visual Studio, and `native`, which is written
from scratch using publicly available information about the PDB format.

> Note: `dia` was the default up to LLDB version 21. `native` is the new default as of
> LLDB 22's release. There are plans to deprecate and completely remove the `dia`-based plugins. As
> such, only `native` parsing will be discussed below. For progress, please see
> [this discourse thread](https://discourse.llvm.org/t/rfc-removing-the-dia-pdb-plugin-from-lldb/87827) and the relevant [tracking issue](https://github.com/llvm/llvm-project/issues/114906).
>
> `native` can be toggled via the `plugin.symbol-file.pdb.reader` setting added in LLDB 22 or using
> the environment variable `LLDB_USE_NATIVE_PDB_READER=0/1`

## Debug node parsing

The first step is to process the raw debug nodes into something usable.
This primarily occurs in the [`DWARFASTParser`](https://github.com/llvm/llvm-project/tree/main/lldb/source/Plugins/SymbolFile/DWARF) and [`PdbAstBuilder`](https://github.com/llvm/llvm-project/tree/main/lldb/source/Plugins/SymbolFile/NativePDB) classes.
These classes are fed a deserialized form of the debug info
generated from [`SymbolFileDWARF`](https://github.com/llvm/llvm-project/blob/main/lldb/source/Plugins/SymbolFile/DWARF/SymbolFileDWARF.h) and [`SymbolFileNativePDB`](https://github.com/llvm/llvm-project/blob/main/lldb/source/Plugins/SymbolFile/NativePDB/SymbolFileNativePDB.h) respectively.
The `SymbolFile` implementers make almost no
transformations to the underlying debug info before passing it to the parsers.
For both PDB and DWARF, the debug info is read using LLVM's debug info handlers.

The parsers translate the nodes into more convenient formats for LLDB's purposes.
For `clang`, these formats are `clang::QualType`, `clang::Decl`, and `clang::DeclContext`,
which are the types `clang` uses internally when compiling C and C++.
Again, using the compiler's representation of types is not a
requirement, but the plugin system was built with it as a possibility.

> Note: The above types will be referred to language-agnostically as `LangType`, `Decl`, and
`DeclContext` when the specific implementation details of `TypeSystemClang` are not relevant.

`LangType` represents a type.
This includes information such as the name of the type, the size and
alignment, its classification (e.g. struct, primitive, pointer), its qualifiers (e.g.
`const`, `volatile`), template arguments, function argument and return types, etc. [Here](https://github.com/Walnut356/llvm-project/blob/13bcfd502452606d69faeea76aec3a06db554af9/lldb/source/Plugins/TypeSystem/Rust/TypeSystemRust.h#L618)
is an example of what a `RustType` might look like.

`Decl` represents any kind of declaration.
It could be a type, a variable, a static field of a
struct, the value that a static or const is initialized with, etc.

`DeclContext` more or less represents a scope.
`DeclContext`s typically contain `Decl`s and other
`DeclContexts`, though the relationship isn't that straight forward.
For example, a function can be both a `Decl` (because function signatures are types),
**and** a `DeclContext`
(because functions contain variable declarations, nested functions declarations, etc.).

The translation process can be quite verbose, but is usually straightforward.
Much of the work here is dependant on the exact information needed to fill out `LangType`,
`Decl`, and `DeclContext`.

Once a node is translated, a pointer to it is type-erased (`void*`) and wrapped in `CompilerType`,
`CompilerDecl`, or `CompilerDeclContext`.
These wrappers associate the them with the `TypeSystem` that owns them.
Methods on these objects delegates to the `TypeSystem`, which casts the `void*` back
to the appropriate `LangType*`/`Decl*`/`DeclContext*` and operates on the internals.
In Rust terms,
the relationship looks something like this:

```Rust
struct CompilerType {
    inner_type: *mut c_void,
    type_system: Arc<dyn TypeSystem>,
}

impl CompilerType {
    pub fn get_byte_size(&self) -> usize {
        self.type_system.get_byte_size(self.lang_type)
    }

}

...

impl TypeSystem for TypeSystemLang {
    pub fn get_byte_size(lang_type: *mut c_void) -> usize {
        let lang_type = lang_type as *mut LangType;

        // Operate on the internals of the LangType to
        // determine its size
        ...
    }
}
```

Source: [`lldb-internals`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/debuginfo/lldb-internals.md#dwarf-vs-pdb).
