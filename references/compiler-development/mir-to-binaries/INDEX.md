# From MIR to binaries, with glossary and background

- Open when wanting the path from optimized MIR through `codegen_crate` to a linked executable. [From MIR to binaries: the codegen stages](from-mir-to-binaries.md).
- Open when writing an optimization that runs before LLVM, or tuning when one is enabled. [MIR optimizations: adding a pass, pass lists and `mir-opt-level`](mir-optimizations.md).
- Open when printing the MIR of a function before or after a pass, or reading the dump file names. [MIR debugging: `-Z dump-mir` and its filters](mir-debugging.md).
- Open when compile-time values are computed by the MIR interpreter that is shared with Miri. [Constant evaluation and the interpreter](constant-evaluation/INDEX.md).
- Open when asking which instances of generic functions are compiled and into which CGU of which crate. [Monomorphization: collection and codegen unit partitioning](monomorphization.md).
- Open when following how locals, operands and statements become LLVM IR. [Lowering MIR to a codegen IR: `codegen_mir`](lowering-mir-to-codegen-ir.md).
- Open when running, updating or debugging LLVM, writing a codegen backend or changing how `#[track_caller]` works. [Code generation and LLVM](code-generation/INDEX.md).
- Open when rustc writes or loads `rlib`, `dylib` and `rmeta` files of dependencies. [Libraries and metadata](libraries-and-metadata/INDEX.md).
- Open when GDB, LLDB or CDB show Rust values wrongly, or DWARF and PDB output must change. [Debug info and debuggers](debug-info/INDEX.md).
- Open when asking what profile data is for, or which run-make and codegen tests cover it. [Profile-guided optimization (PGO): what it is and how it is tested](profile-guided-optimization.md).
- Open when following `-C profile-generate` and `-C profile-use` from flags to LLVM passes and the runtime. [How PGO is implemented in `rustc`](pgo-implementation-in-rustc.md).
- Open when working on `-C instrument-coverage` in the compiler, its runtime or its tests. [LLVM source-based code coverage](llvm-source-based-code-coverage/INDEX.md).
- Open when AddressSanitizer, ThreadSanitizer, CFI or a related tool must work with rustc or a new target. [Sanitizers support](sanitizers-support/INDEX.md).
- Open when general concepts such as control-flow graphs, dataflow or quantifiers need an introduction. [Background topics for compiler readers](background-topics/INDEX.md).
- Open when a compiler term, abbreviation or key type needs a definition, or background talks, papers and books are wanted. [Compiler glossary, code index and reading lists](glossary-and-reading/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
