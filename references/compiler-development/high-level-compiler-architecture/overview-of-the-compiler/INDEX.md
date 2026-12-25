# Overview of the compiler

- Open when asking how command-line options and source text become tokens, an expanded `AST` and early errors. [Overview of the compiler: invocation, lexing and parsing](invocation-lexing-and-parsing.md).
- Open when asking where type checking, borrow checking, optimization and monomorphization happen after parsing. [What the compiler does to your code: `AST` lowering, `MIR` lowering and code generation](lowering-and-code-generation.md).
- Open when asking which constraints on speed, memory and correctness shaped the compiler's design. [How the compiler does it: goals, `ty::Ty`, parallelism and bootstrapping](design-goals-and-choices.md).
- Open when choosing the form of the program on which an analysis or lint should work. [Intermediate representations: tokens, `AST`, `HIR`, `THIR`, `MIR` and LLVM IR](intermediate-representations.md).
- Open when asking why `rustc` computes types or MIR on demand and what `TyCtxt` and `tcx` are. [Queries instead of passes: how compilation is organized](queries-and-incremental-compilation.md).
- Open when looking for the crate, main function and guide chapter of a compilation phase. [Overview of the compiler: references to definitions and entry points](definitions-and-entry-points.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
