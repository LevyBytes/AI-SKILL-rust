# Assembly tests in `tests/assembly-llvm`

The tests in [`tests/assembly-llvm`](https://github.com/rust-lang/rust/tree/HEAD/tests/assembly-llvm) test LLVM assembly output.
They compile the test with the `--emit asm` flag to emit a `.s` file with the assembly output.
They then run the LLVM [FileCheck](https://llvm.org/docs/CommandGuide/FileCheck.html) tool.

Each test should be annotated with the `//@ assembly-output:` directive with a
value of either `emit-asm` or `ptx-linker` to indicate the type of assembly output.

Then, they should be annotated with various `// CHECK` comments to check the assembly output.
See the [FileCheck](https://llvm.org/docs/CommandGuide/FileCheck.html) documentation for a tutorial and more information.

See also the [codegen tests](codegen-tests.md) for a similar set of tests.

If you need to work with `#![no_std]` cross-compiling tests,
consult the [`minicore` test auxiliary](minicore-core-stubs.md) chapter.

Source: [`compiletest`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/compiletest.md#assembly-tests).
