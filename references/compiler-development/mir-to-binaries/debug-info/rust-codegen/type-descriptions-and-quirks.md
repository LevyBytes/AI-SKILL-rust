# Rust codegen of debug info: type information and format quirks

## Rust codegen

The first phase in debug info generation requires Rust to inspect the MIR of the program and
communicate it to LLVM.
This is primarily done in [`rustc_codegen_llvm/debuginfo`](https://github.com/rust-lang/rust/tree/main/compiler/rustc_codegen_llvm/src/debuginfo), though
some type-name processing exists in [`rustc_codegen_ssa/debuginfo`](https://github.com/rust-lang/rust/tree/main/compiler/rustc_codegen_ssa/src/debuginfo).
Rust communicates to LLVM via the `DIBuilder` API,
a thin wrapper around LLVM's internals that exists in [rustc_llvm](https://github.com/rust-lang/rust/tree/main/compiler/rustc_llvm).

## Type information

Type information typically consists of the type name, size, alignment, as well as things like
fields, generic parameters, and storage modifiers if they are relevant.
Much of this work happens in [rustc_codegen_llvm/src/debuginfo/metadata](https://github.com/rust-lang/rust/blob/main/compiler/rustc_codegen_llvm/src/debuginfo/metadata.rs).

It is important to keep in mind that the goal is not necessarily "represent types exactly how they
appear in Rust", rather it is to represent them in a way that allows debuggers to most accurately
reconstruct the data during debugging.
This distinction is vital to understanding the core work that
occurs on this layer; many changes made here will be for the purpose of working around debugger
limitations when no other option will work.

## Quirks

Rust's generated DI nodes "pretend" to be C/C++ for both CDB and LLDB's sake.
This can result in some unintuitive and non-idiomatic debug info.

## DWARF vs PDB

While most of the type information is fairly straight forward, one notable issue is the debug info
format of the target.
Each format has different semantics and limitations, as such they require
slightly different debug info in some cases.
This is gated by calls to [`cpp_like_debuginfo`](https://github.com/rust-lang/rust/blob/main/compiler/rustc_codegen_ssa/src/debuginfo/type_names.rs#L813).

## Source information

TODO

Source: [`rust-codegen`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/debuginfo/rust-codegen.md).
