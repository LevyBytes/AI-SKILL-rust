# Inline assembly: adding an architecture and its tests

## Adding support for new architectures

Adding inline assembly support to an architecture is mostly a matter of defining the registers and
register classes for that architecture.
All the definitions for register classes are located in
`compiler/rustc_target/asm/`.

Additionally you will need to implement lowering of these register classes to LLVM constraint codes
in `compiler/rustc_codegen_llvm/asm.rs`.

When adding a new architecture, make sure to cross-reference with the LLVM source code:

- LLVM has restrictions on which types can be used with a particular constraint code.
  Refer to the `getRegForInlineAsmConstraint` function
  in `lib/Target/${ARCH}/${ARCH}ISelLowering.cpp`.
- LLVM reserves certain registers for its internal use,
  which causes them to not be saved/restored properly around inline assembly blocks.
  These registers are listed in the `getReservedRegs`
  function in `lib/Target/${ARCH}/${ARCH}RegisterInfo.cpp`.
  Any "conditionally" reserved register,
  such as the frame/base pointer,
  must always be treated as reserved for Rust purposes because we
  can't know ahead of time whether a function will require a frame/base pointer.

## Tests

Various tests for inline assembly are available:

- `tests/assembly-llvm/asm`
- `tests/ui/asm`
- `tests/codegen-llvm/asm-*`

Every architecture supported by inline assembly must have exhaustive tests in
`tests/assembly-llvm/asm` which test all combinations of register classes and types.

Source: [`asm`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/asm.md#adding-support-for-new-architectures).
