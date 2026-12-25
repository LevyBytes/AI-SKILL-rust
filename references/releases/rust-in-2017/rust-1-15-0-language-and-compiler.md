# Rust 1.15.0 (2017-02-02): Language, Compiler, Compiler Performance and Misc

## Language

* Basic procedural macros allowing custom `#[derive]`, aka "macros 1.1", are
  stable. This allows popular code-generating crates like Serde and Diesel to
  work ergonomically. [RFC 1681](https://github.com/rust-lang/rfcs/blob/master/text/1681-macros-1.1.md).
* [Tuple structs may be empty. Unary and empty tuple structs may be instantiated
  with curly braces](https://github.com/rust-lang/rust/pull/36868). Part of [RFC 1506](https://github.com/rust-lang/rfcs/pull/1506).
* [A number of minor changes to name resolution have been activated](https://github.com/rust-lang/rust/pull/37127).
  They add up to more consistent semantics, allowing for future evolution of
  Rust macros. Specified in [RFC 1560](https://github.com/rust-lang/rfcs/blob/master/text/1560-name-resolution.md), see its section on ["changes"](https://github.com/rust-lang/rfcs/blob/master/text/1560-name-resolution.md#changes-to-name-resolution-rules) for
  details of what is different. The breaking changes here have been transitioned
  through the [`legacy_imports`](https://github.com/rust-lang/rust/pull/38271) lint since 1.14, with no known regressions.
* [In `macro_rules`, `path` fragments can now be parsed as type parameter
  bounds](https://github.com/rust-lang/rust/pull/38279)
* [`?Sized` can be used in `where` clauses](https://github.com/rust-lang/rust/pull/37791)
* [There is now a limit on the size of monomorphized types and it can be
  modified with the `#![type_size_limit]` crate attribute, similarly to
  the `#![recursion_limit]` attribute](https://github.com/rust-lang/rust/pull/37789)

## Compiler

* [On Windows, the compiler will apply dllimport attributes when linking to
  extern functions](https://github.com/rust-lang/rust/pull/37973). Additional attributes and flags can control which
  library kind is linked and its name. [RFC 1717](https://github.com/rust-lang/rfcs/blob/master/text/1717-dllimport.md).
* [Rust-ABI symbols are no longer exported from cdylibs](https://github.com/rust-lang/rust/pull/38117)
* [The `--test` flag works with procedural macro crates](https://github.com/rust-lang/rust/pull/38107)
* [Fix `extern "aapcs" fn` ABI](https://github.com/rust-lang/rust/pull/37814)
* [The `-C no-stack-check` flag is deprecated](https://github.com/rust-lang/rust/pull/37636). It does nothing.
* [The `format!` expander recognizes incorrect `printf` and shell-style
  formatting directives and suggests the correct format](https://github.com/rust-lang/rust/pull/37613).
* [Only report one error for all unused imports in an import list](https://github.com/rust-lang/rust/pull/37456)

## Compiler Performance

* [Avoid unnecessary `mk_ty` calls in `Ty::super_fold_with`](https://github.com/rust-lang/rust/pull/37705)
* [Avoid more unnecessary `mk_ty` calls in `Ty::super_fold_with`](https://github.com/rust-lang/rust/pull/37979)
* [Don't clone in `UnificationTable::probe`](https://github.com/rust-lang/rust/pull/37848)
* [Remove `scope_auxiliary` to cut RSS by 10%](https://github.com/rust-lang/rust/pull/37764)
* [Use small vectors in type walker](https://github.com/rust-lang/rust/pull/37760)
* [Macro expansion performance was improved](https://github.com/rust-lang/rust/pull/37701)
* [Change `HirVec<P<T>>` to `HirVec<T>` in `hir::Expr`](https://github.com/rust-lang/rust/pull/37642)
* [Replace FNV with a faster hash function](https://github.com/rust-lang/rust/pull/37229)

## Misc

* [The Rust build system is now written in Rust](https://github.com/rust-lang/rust/pull/37817). The Makefiles may
  continue to be used in this release by passing `--disable-rustbuild` to the
  configure script, but they will be deleted soon. Note that the new build
  system uses a different on-disk layout that will likely affect any scripts
  building Rust.
* [Rust supports i686-unknown-openbsd](https://github.com/rust-lang/rust/pull/38086). Tier 3 support. No testing or
  releases.
* [Rust supports the MSP430](https://github.com/rust-lang/rust/pull/37627). Tier 3 support. No testing or releases.
* [Rust supports the ARMv5TE architecture](https://github.com/rust-lang/rust/pull/37615). Tier 3 support. No testing or
  releases.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
