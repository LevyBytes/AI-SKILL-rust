# Source code representation: AST, HIR, THIR and MIR

- Open when wanting an overview of how user input turns into a series of IRs. [Source code representation: from command line to IRs](source-code-representation.md).
- Open when work concerns parsing, macros, name resolution, attributes, `#[test]`, `panic!` or feature gates. [Syntax and the AST](syntax-and-the-ast/INDEX.md).
- Open when compiler code reads HIR nodes, lowers syntax to them or parses builtin attributes. [The HIR (high-level IR)](the-hir-high-level-ir/INDEX.md).
- Open when an unbraced argument such as `N` in `Foo<N>` parses as a type but resolves to a const. [Ambiguous type and const arguments: positions and paths](type-or-const-generic-arguments.md).
- Open when `Foo<_>` may stand for a type or a const, and a HIR visitor or lowering must handle both. [Inferred arguments (`_`): `AmbigArg` in HIR](inferred-generic-arguments.md).
- Open when working on MIR building or exhaustiveness checks, or printing the tree with `-Zunpretty=thir-flat`. [The THIR: typed bodies between HIR and MIR](the-thir.md).
- Open when reading, building, visiting or transforming MIR bodies. [The MIR (mid-level IR)](the-mir-mid-level-ir/INDEX.md).
- Open when the compiler's handling of `asm!` must be changed or extended to an architecture. [Inline assembly](inline-assembly/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
