# Crate libraries: `rlib`, `dylib` and `rmeta` files

## Libraries and metadata

When the compiler sees a reference to an external crate, it needs to load some
information about that crate.
This chapter gives an overview of that process,
and the supported file formats for crate libraries.

## Libraries

A crate dependency can be loaded from an `rlib`, `dylib`, or `rmeta` file.
A key point of these file formats is that they contain `rustc`-specific
[*metadata*](metadata.md).
This metadata allows the compiler to discover enough
information about the external crate to understand the items it contains,
which macros it exports, and *much* more.

### rlib

An `rlib` is an [archive file](<https:/en.wikipedia.org/wiki/Ar_(Unix)>), which is similar to a tar file.
This file format is specific to `rustc`, and may change over time.
This file contains:

* Object code, which is the result of code generation.
  This is used during regular linking.
  There is a separate `.o` file for each [codegen unit](../code-generation/what-is-llvm-and-how-rustc-uses-it.md).
  The codegen step can be skipped with the [`-C linker-plugin-lto`](../../../compiler/command-line-arguments/codegen-options/lto-linker-plugin-lto-and-embed-bitcode.md#linker-plugin-lto) CLI option,
  which means each `.o` file will only contain LLVM bitcode.
* [LLVM bitcode](https://llvm.org/docs/BitCodeFormat.html), which is a binary representation of LLVM's intermediate
  representation, which is embedded as a section in the `.o` files.
  This can be used for [Link Time Optimization](https://llvm.org/docs/LinkTimeOptimization.html) (LTO).
  This can be removed with the
  [`-C embed-bitcode=no`](../../../compiler/command-line-arguments/codegen-options/lto-linker-plugin-lto-and-embed-bitcode.md#embed-bitcode) CLI option to improve compile times
  and reduce disk space if LTO is not needed.
* `rustc` [metadata](metadata.md), in a file named `lib.rmeta`.
* A symbol table, which is essentially a list of symbols with offsets to the
  object files that contain that symbol.
  This is pretty standard for archive files.

### dylib

A `dylib` is a platform-specific shared library.
It includes the `rustc` [metadata](metadata.md) in a special link section called `.rustc`.

### rmeta

An `rmeta` file is a custom binary format that contains the [metadata](metadata.md) for the crate.
This file can be used for fast "checks" of a project by skipping all code
generation (as is done with `cargo check`), collecting enough information for
documentation (as is done with `cargo doc`), or for [pipelining](pipelining.md).
This file is created if the [`--emit=metadata`](../../../compiler/command-line-arguments/emit-output-file-and-out-dir.md) CLI option is used.

`rmeta` files do not support linking, since they do not contain compiled object files.

Source: [`libs-and-metadata`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/backend/libs-and-metadata.md).
