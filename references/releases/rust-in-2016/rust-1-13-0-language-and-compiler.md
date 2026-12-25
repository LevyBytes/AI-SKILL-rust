# Rust 1.13.0 (2016-11-10): Language, Compiler, Diagnostics, Compile-time Optimizations and Misc

## Language

* [Stabilize the `?` operator](https://github.com/rust-lang/rust/pull/36995). `?` is a simple way to propagate
  errors, like the `try!` macro, described in [RFC 0243](https://github.com/rust-lang/rfcs/blob/master/text/0243-trait-based-exception-handling.md).
* [Stabilize macros in type position](https://github.com/rust-lang/rust/pull/36014). Described in [RFC 873](https://github.com/rust-lang/rfcs/blob/master/text/0873-type-macros.md).
* [Stabilize attributes on statements](https://github.com/rust-lang/rust/pull/36995). Described in [RFC 0016](https://github.com/rust-lang/rfcs/blob/master/text/0016-more-attributes.md).
* [Fix `#[derive]` for empty tuple structs/variants](https://github.com/rust-lang/rust/pull/35728)
* [Fix lifetime rules for 'if' conditions](https://github.com/rust-lang/rust/pull/36029)
* [Avoid loading and parsing unconfigured non-inline modules](https://github.com/rust-lang/rust/pull/36482)

## Compiler

* [Add the `-C link-arg` argument](https://github.com/rust-lang/rust/pull/36574)
* [Remove the old AST-based backend from rustc_trans](https://github.com/rust-lang/rust/pull/35764)
* [Don't enable NEON by default on armv7 Linux](https://github.com/rust-lang/rust/pull/35814)
* [Fix debug line number info for macro expansions](https://github.com/rust-lang/rust/pull/35238)
* [Do not emit "class method" debuginfo for types that are not
  DICompositeType](https://github.com/rust-lang/rust/pull/36008)
* [Warn about multiple conflicting #[repr] hints](https://github.com/rust-lang/rust/pull/34623)
* [When sizing DST, don't double-count nested struct prefixes](https://github.com/rust-lang/rust/pull/36351)
* [Default RUST_MIN_STACK to 16MiB for now](https://github.com/rust-lang/rust/pull/36505)
* [Improve rlib metadata format](https://github.com/rust-lang/rust/pull/36551). Reduces rlib size significantly.
* [Reject macros with empty repetitions to avoid infinite loop](https://github.com/rust-lang/rust/pull/36721)
* [Expand macros without recursing to avoid stack overflows](https://github.com/rust-lang/rust/pull/36214)

## Diagnostics

* [Replace macro backtraces with labeled local uses](https://github.com/rust-lang/rust/pull/35702)
* [Improve error message for misplaced doc comments](https://github.com/rust-lang/rust/pull/33922)
* [Buffer unix and lock windows to prevent message interleaving](https://github.com/rust-lang/rust/pull/35975)
* [Update lifetime errors to specifically note temporaries](https://github.com/rust-lang/rust/pull/36171)
* [Special case a few colors for Windows](https://github.com/rust-lang/rust/pull/36178)
* [Suggest `use self` when such an import resolves](https://github.com/rust-lang/rust/pull/36289)
* [Be more specific when type parameter shadows primitive type](https://github.com/rust-lang/rust/pull/36338)
* Many minor improvements

## Compile-time Optimizations

* [Compute and cache HIR hashes at beginning](https://github.com/rust-lang/rust/pull/35854)
* [Don't hash types in loan paths](https://github.com/rust-lang/rust/pull/36004)
* [Cache projections in trans](https://github.com/rust-lang/rust/pull/35761)
* [Optimize the parser's last token handling](https://github.com/rust-lang/rust/pull/36527)
* [Only instantiate #[inline] functions in codegen units referencing
  them](https://github.com/rust-lang/rust/pull/36524). This leads to big improvements in cases where crates export
  define many inline functions without using them directly.
* [Lazily allocate TypedArena's first chunk](https://github.com/rust-lang/rust/pull/36592)
* [Don't allocate during default HashSet creation](https://github.com/rust-lang/rust/pull/36734)

## Misc

* [Remove unmaintained style guide](https://github.com/rust-lang/rust/pull/35124)
* [Add s390x support](https://github.com/rust-lang/rust/pull/36369)
* [Initial work at Haiku OS support](https://github.com/rust-lang/rust/pull/36727)
* [Add mips-uclibc targets](https://github.com/rust-lang/rust/pull/35734)
* [Crate-ify compiler-rt into compiler-builtins](https://github.com/rust-lang/rust/pull/35021)
* [Add rustc version info (git hash + date) to dist tarball](https://github.com/rust-lang/rust/pull/36213)
* Many documentation improvements

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
