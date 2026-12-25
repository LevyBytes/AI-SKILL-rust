# Refactoring `rustc_codegen_llvm`: the code before and after

## Backend Agnostic Codegen

[`rustc_codegen_ssa`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_codegen_ssa/index.html) provides an abstract interface for all backends to implement,
namely LLVM, [Cranelift](https://github.com/rust-lang/rustc_codegen_cranelift), and [GCC](https://github.com/rust-lang/rustc_codegen_gcc).

Below is some background information on the refactoring that created this abstract interface.

## Refactoring of `rustc_codegen_llvm`

by Denis Merigoux, October 23rd 2018

## State of the code before the refactoring

All the code related to the compilation of MIR into LLVM IR was contained
inside the `rustc_codegen_llvm` crate.
Here is the breakdown of the most important elements:

* the `back` folder (7,800 LOC) implements the mechanisms for creating the
  different object files and archive through LLVM, but also the communication
  mechanisms for parallel code generation;
* the `debuginfo` (3,200 LOC) folder contains all code that passes debug information down to LLVM;
* the `llvm` (2,200 LOC) folder defines the FFI necessary to communicate with
  LLVM using the C++ API;
* the `mir` (4,300 LOC) folder implements the actual lowering from MIR to LLVM IR;
* the `base.rs` (1,300 LOC) file contains some helper functions but also the
  high-level code that launches the code generation and distributes the work.
* the `builder.rs` (1,200 LOC) file contains all the functions generating
  individual LLVM IR instructions inside a basic block;
* the `common.rs` (450 LOC) contains various helper functions and all the
  functions generating LLVM static values;
* the `type_.rs` (300 LOC) defines most of the type translations to LLVM IR.

The goal of this refactoring is to separate inside this crate code that is
specific to LLVM from code that can be reused for other rustc backends.
For instance,
the `mir` folder is almost entirely backend-specific,
but it relies heavily on other parts of the crate.
The separation of the code must not affect the logic of the code,
nor its performance.

For these reasons, the separation process involves two transformations that
have to be done at the same time for the resulting code to compile:

1. Replace all LLVM-specific types by generics inside function signatures
   and structure definitions
2. Encapsulate all functions calling the LLVM FFI inside a set of traits that
   will define the interface between backend-agnostic code and the backend

While LLVM-specific code will be left in `rustc_codegen_llvm`, all the new
traits and backend-agnostic code will be moved in `rustc_codegen_ssa` (name suggestion by @eddyb).

## State of the code after the refactoring

The traits offer an API which is very similar to the API of LLVM.
This is not the best solution since LLVM has a very special way of doing things:
when adding another backend,
the traits definition might be changed in order to offer more flexibility.

However, the current separation between backend-agnostic and LLVM-specific code
has allowed the reuse of a significant part of the old `rustc_codegen_llvm`.
Here is the new LOC breakdown between backend-agnostic (BA) and LLVM for the
most important elements:

* `back` folder: 3,800 (BA) vs 4,100 (LLVM);
* `mir` folder: 4,400 (BA) vs 0 (LLVM);
* `base.rs`: 1,100 (BA) vs 250 (LLVM);
* `builder.rs`: 1,400 (BA) vs 0 (LLVM);
* `common.rs`: 350 (BA) vs 350 (LLVM);

The `debuginfo` folder has been left almost untouched by the splitting and is specific to LLVM.
Only its high-level features have been traitified.

The new `traits` folder has 1500 LOC only for trait definitions.
Overall,
the 27,000 LOC-sized old `rustc_codegen_llvm` code has been split into the new
18,500 LOC-sized new `rustc_codegen_llvm` and the 12,000 LOC-sized `rustc_codegen_ssa`.
We can say that this refactoring allowed the reuse of
approximately 10,000 LOC that would otherwise have had to be duplicated between
the multiple backends of `rustc`.

The refactored version of `rustc`'s backend introduced no regression over the
test suite nor in performance benchmark, which is in coherence with the nature
of the refactoring that used only compile-time parametricity (no trait objects).

Source: [`backend-agnostic`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/backend/backend-agnostic.md).
