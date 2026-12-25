# Complications of bootstrapping: `--cfg bootstrap` and `RUSTC_BOOTSTRAP`

Since the build system uses the current beta compiler to build a `stage1` bootstrapping compiler,
the compiler source code can't use some features until
they reach beta (because otherwise the beta compiler doesn't support them).
On the other hand, for [compiler intrinsics](../mir-to-binaries/glossary-and-reading/glossary-stages-and-data-structures.md) and internal features,
the features _have_ to be used.
Additionally, the compiler makes heavy use of `nightly` features (`#![feature(...)]`).
How can we resolve this problem?

There are two methods used:

1. The build system sets `--cfg bootstrap` when building with `stage0`,
   so we can use `cfg(not(bootstrap))` to only use features when built with `stage1`.
   Setting `--cfg bootstrap` in this way is used for features that were just stabilized,
   which require `#![feature(...)]` when built with `stage0`, but not for `stage1`.
2. The build system sets `RUSTC_BOOTSTRAP=1`.
   This special variable means to
   _break the stability guarantees_ of Rust: allowing use of `#![feature(...)]`
   with a compiler that's not `nightly`.
   _Setting `RUSTC_BOOTSTRAP=1` should never be used except when bootstrapping the compiler._

Source: [`what-bootstrapping-does`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/building/bootstrapping/what-bootstrapping-does.md#complications-of-bootstrapping).
