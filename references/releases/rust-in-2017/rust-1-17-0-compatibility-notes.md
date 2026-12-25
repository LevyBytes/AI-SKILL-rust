# Rust 1.17.0 (2017-04-27): Compatibility Notes

* [Rust 1.17 does not correctly detect the MSVC 2017 linker](https://github.com/rust-lang/rust/issues/38584). As a
  workaround, either use MSVC 2015 or run vcvars.bat.
* [When coercing to an unsized type lifetimes must be equal](https://github.com/rust-lang/rust/pull/40319). That is,
  disallow subtyping between `T` and `U` when `T: Unsize<U>`, e.g. coercing
  `&mut [&'a X; N]` to `&mut [&'b X]` requires `'a` be equal to `'b`. Soundness
  fix.
* [`format!` and `Display::to_string` panic if an underlying formatting
  implementation returns an error](https://github.com/rust-lang/rust/pull/40117). Previously the error was silently
  ignored. It is incorrect for `write_fmt` to return an error when writing
  to a string.
* [In-tree crates are verified to be unstable](https://github.com/rust-lang/rust/pull/39851). Previously, some minor
  crates were marked stable and could be accessed from the stable toolchain.
* [Rust git source no longer includes vendored crates](https://github.com/rust-lang/rust/pull/39728). Those that need
  to build with vendored crates should build from release tarballs.
* [Fix inert attributes from `proc_macro_derives`](https://github.com/rust-lang/rust/pull/39572)
* [During crate resolution, rustc prefers a crate in the sysroot if two crates
  are otherwise identical](https://github.com/rust-lang/rust/pull/39518). Unlikely to be encountered outside the Rust
  build system.
* [Fixed bugs around how type inference interacts with dead-code](https://github.com/rust-lang/rust/pull/39485). The
  existing code generally ignores the type of dead-code unless a type-hint is
  provided; this can cause surprising inference interactions particularly around
  defaulting. The new code uniformly ignores the result type of dead-code.
* [Tuple-struct constructors with private fields are no longer visible](https://github.com/rust-lang/rust/pull/38932)
* [Lifetime parameters that do not appear in the arguments are now considered
  early-bound](https://github.com/rust-lang/rust/pull/38897), resolving a soundness bug (#[32330](https://github.com/rust-lang/rust/issues/32330)). The
  `hr_lifetime_in_assoc_type` future-compatibility lint has been in effect since
  April of 2016.
* [rustdoc: fix doctests with non-feature crate attributes](https://github.com/rust-lang/rust/pull/38161)
* [Make transmuting from fn item types to pointer-sized types a hard
  error](https://github.com/rust-lang/rust/pull/34198)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
