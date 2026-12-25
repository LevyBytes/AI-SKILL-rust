# Debugging the compiler: `-Z` flags and other debugging chapters

## Debugging the compiler

This chapter contains a few tips to debug the compiler.
These tips aim to be useful no matter what you are working on.
Some of the other chapters have
advice about specific parts of the compiler (e.g. the [Queries Debugging and
Testing chapter](../../high-level-compiler-architecture/queries-demand-driven-compilation/incremental-compilation/testing-the-dependency-graph.md) or the [LLVM Debugging chapter](../../mir-to-binaries/code-generation/debugging-llvm/minimizing-and-llvm-assertions.md)).

## `-Z` flags

The compiler has a bunch of `-Z *` flags.
These are unstable flags that are only enabled on nightly.
Many of them are useful for debugging.
To get a full listing of `-Z` flags, use `-Z help`.

One useful flag is `-Z verbose-internals`, which generally enables printing more
info that could be useful for debugging.

Right below you can find elaborate explainers on a selected few.

## Debugging borrowcheck

Debugging the borrow checker has [its own chapter](../../analysis/the-borrow-checker/region-graph-dumps.md).

Source: [`compiler-debugging`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/compiler-debugging.md).
