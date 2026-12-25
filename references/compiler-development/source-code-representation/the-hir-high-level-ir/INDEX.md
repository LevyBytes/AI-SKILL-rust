# The HIR (high-level IR)

- Open when asking how the HIR differs from the AST and where items and bodies are stored. [The HIR: desugared syntax, out-of-band storage and `Crate`](the-hir-and-the-crate-type.md).
- Open when converting between ids through `TyCtxt`, or fetching the node or body of a definition. [HIR identifiers, operations and bodies: `DefId`, `HirId` and `BodyId`](identifiers-operations-and-bodies.md).
- Open when a syntax form such as a `for` loop is desugared, or new node ids must follow the lowering rules. [AST lowering: from AST to HIR](ast-lowering.md).
- Open when a builtin attribute needs a parsed form that later passes read with `find_attr!`. [Attribute parsing: adding a parser in `rustc_attr_parsing`](attribute-parsing.md).
- Open when printing how code was desugared, or matching a `DefId` to source text. [HIR debugging: `-Z unpretty=hir` and `hir-tree`](hir-debugging.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
