# Rust 1.5.0 (2015-12-10): Breaking Changes

* The rules determining when a particular lifetime must outlive
  a particular value (known as '[dropck](../../unsafe-rust/ownership/drop-check/drop-order-and-the-outlives-relationship.md)') have been [modified
  to not rely on parametricity](https://github.com/rust-lang/rfcs/blob/master/text/1238-nonparametric-dropck.md).
* [Implementations of `AsRef` and `AsMut` were added to `Box`, `Rc`,
  and `Arc`](https://github.com/rust-lang/rust/pull/28811). Because these smart pointer types implement
  `Deref`, this causes breakage in cases where the interior type
  contains methods of the same name.
* [Correct a bug in Rc/Arc](https://github.com/rust-lang/rust/pull/29110) that caused [dropck](../../unsafe-rust/ownership/drop-check/drop-order-and-the-outlives-relationship.md) to be unaware
  that they could drop their content. Soundness fix.
* All method invocations are [properly checked](https://github.com/rust-lang/rust/pull/28669) for
  [well-formedness](https://github.com/rust-lang/rfcs/blob/master/text/1214-projections-lifetimes-and-wf.md). Soundness fix.
* Traits whose supertraits contain `Self` are [not object
  safe](https://github.com/rust-lang/rust/pull/29259). Soundness fix.
* Target specifications support a [`no_default_libraries`](https://github.com/rust-lang/rust/pull/28578)
  setting that controls whether `-nodefaultlibs` is passed to the
  linker, and in turn the `is_like_windows` setting no longer affects
  the `-nodefaultlibs` flag.
* `#[derive(Show)]`, long-deprecated, [has been removed](https://github.com/rust-lang/rust/pull/29148).
* The `#[inline]` and `#[repr]` attributes [can only appear
  in valid locations](https://github.com/rust-lang/rust/pull/28650).
* Native libraries linked from the local crate are [passed to
  the linker before native libraries from upstream crates](https://github.com/rust-lang/rust/pull/28605).
* Two rarely-used attributes, `#[no_debug]` and
  `#[omit_gdb_pretty_printer_section]` [are feature gated](https://github.com/rust-lang/rust/pull/28522).
* Negation of unsigned integers, which has been a warning for
  several releases, [is now behind a feature gate and will
  generate errors](https://github.com/rust-lang/rust/pull/28468).
* The parser accidentally accepted visibility modifiers on
  enum variants, a bug [which has been fixed](https://github.com/rust-lang/rust/pull/28442).
* [A bug was fixed that allowed `use` statements to import unstable
  features](https://github.com/rust-lang/rust/pull/28364).

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
