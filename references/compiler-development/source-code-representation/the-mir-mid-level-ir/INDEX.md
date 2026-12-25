# The MIR (mid-level IR)

- Open when finding the crate or struct for `Body`, basic blocks, places, rvalues or operands. [MIR: purpose, code locations and data types](introduction-and-data-types.md).
- Open when basic blocks, places and rvalues are new, or the `let mut _1` and `debug` lines at the top of a MIR body must be read. [Key MIR vocabulary: concepts, variable declarations and debuginfo](concepts-and-variable-declarations.md).
- Open when reading `StorageLive`, assignments and calls with successor blocks in the output for a small function. [Key MIR vocabulary: basic blocks, terminators and the rvalue grammar](basic-blocks-and-rvalue-grammar.md).
- Open when choosing between `mir::Const` and `ty::Const`, or asking how a value used in the type system is stored. [Representing constants in MIR: constant values, `ValTree`s and promoted constants](representing-constants.md).
- Open when writing a builder function that threads basic blocks and returns `BlockAnd<T>`. [MIR construction: `mir_built` and `unpack!`](construction-and-unpack.md).
- Open when an expression must become a `Place`, `Rvalue`, `Operand` or temporary, or a `match` becomes `SwitchInt`. [Lowering expressions to MIR: operators, calls, conditions and aggregates](lowering-expressions.md).
- Open when an analysis or transformation must walk every statement or place of a `Body`. [MIR visitor: `Visitor`, `MutVisitor` and traversal order](mir-visitor.md).
- Open when code needs MIR at a certain stage, or a lint or transformation has to be registered with the query that runs it. [MIR queries and passes: from `mir_built` to `optimized_mir`, and writing a `MirPass`](queries-and-passes.md).
- Open when the compiler panics on a stolen result, or a query reads MIR that a later query consumes. [MIR stealing: `Steal` and the `mir_promoted` query order](stealing.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
