# Debugging LLVM and codegen bugs

- Open when a crash without an ICE message needs a small reproduction and a compiler with internal checks. [Debugging LLVM: minimizing the example and LLVM assertions](minimizing-and-llvm-assertions.md).
- Open when extracting IR or `.bc` files for `opt` or `llc`, from rustc or a Cargo build. [Getting raw LLVM input: `--emit=llvm-ir`, `save-temps` and `-print-after-all`](raw-llvm-input.md).
- Open when finding the pass that breaks a program with `-opt-bisect-limit`, or passing options through `-C llvm-args`. [Investigating LLVM optimization passes and useful compiler options](optimization-passes-and-compiler-options.md).
- Open when the problem is confirmed in LLVM and needs a Godbolt example, a report or a cherry-pick. [Filing LLVM bug reports, porting fixes and getting help](reporting-and-porting-fixes.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
