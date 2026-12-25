# Rust 1.16.0 (2017-03-16): Language, Compiler and Misc

## Language

* [The compiler's `dead_code` lint now accounts for type aliases](https://github.com/rust-lang/rust/pull/38051).
* [Uninhabitable enums (those without any variants) no longer permit wildcard
  match patterns](https://github.com/rust-lang/rust/pull/38069)
* [Clean up semantics of `self` in an import list](https://github.com/rust-lang/rust/pull/38313)
* [`Self` may appear in `impl` headers](https://github.com/rust-lang/rust/pull/38920)
* [`Self` may appear in struct expressions](https://github.com/rust-lang/rust/pull/39282)

## Compiler

* [`rustc` now supports `--emit=metadata`, which causes rustc to emit
  a `.rmeta` file containing only crate metadata](https://github.com/rust-lang/rust/pull/38571). This can be
  used by tools like the Rust Language Service to perform
  metadata-only builds.
* [Levenshtein based typo suggestions now work in most places, while
  previously they worked only for fields and sometimes for local
  variables](https://github.com/rust-lang/rust/pull/38927). Together with the overhaul of "no
  resolution"/"unexpected resolution" errors (#[38154](https://github.com/rust-lang/rust/pull/38154)) they result in
  large and systematic improvement in resolution diagnostics.
* [Fix `transmute::<T, U>` where `T` requires a bigger alignment than
  `U`](https://github.com/rust-lang/rust/pull/38670)
* [rustc: use -Xlinker when specifying an rpath with ',' in it](https://github.com/rust-lang/rust/pull/38798)
* [`rustc` no longer attempts to provide "consider using an explicit
  lifetime" suggestions](https://github.com/rust-lang/rust/pull/37057). They were inaccurate.

## Misc

* [`rustdoc` has a `--sysroot` argument that, like `rustc`, specifies
  the path to the Rust implementation](https://github.com/rust-lang/rust/pull/38589)
* [The `armv7-linux-androideabi` target no longer enables NEON
  extensions, per Google's ABI guide](https://github.com/rust-lang/rust/pull/38413)
* [The stock standard library can be compiled for Redox OS](https://github.com/rust-lang/rust/pull/38401)
* [Rust has initial SPARC support](https://github.com/rust-lang/rust/pull/38726). Tier 3. No builds
  available.
* [Rust has experimental support for Nvidia PTX](https://github.com/rust-lang/rust/pull/38559). Tier 3. No
  builds available.
* [Fix backtraces on i686-pc-windows-gnu by disabling FPO](https://github.com/rust-lang/rust/pull/39379)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
