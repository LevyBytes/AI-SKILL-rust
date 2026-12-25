# Rust 1.3.0 (2015-09-17): Language and Misc

## Language

* The [new object lifetime defaults](https://github.com/rust-lang/rfcs/blob/master/text/1156-adjust-default-object-bounds.md) have been [turned
  on](https://github.com/rust-lang/rust/pull/27045) after a cycle of warnings about the change.
* Semicolons may [now follow types and paths in
  macros](https://github.com/rust-lang/rust/pull/27000).
* The behavior of [`size_of_val`](../../core/mem/size-of-val-function.md) and [`align_of_val`](../../core/mem/align-of-and-align-of-val.md) is
  [more sane for dynamically sized types](https://github.com/rust-lang/rust/pull/27351). Code that relied on
  the previous behavior is not known to exist, and suspected to be
  broken.
* `'static` variables [may now be recursive](https://github.com/rust-lang/rust/pull/26630).
* `ref` bindings choose between [`Deref`](../../core/ops/deref-trait/deref-trait-and-example.md) and [`DerefMut`](../../core/ops/deref-trait/deref-mut-trait.md)
  implementations correctly.
* The `dropck` rules, which checks that destructors can't access
  destroyed values, [have been updated](../../unsafe-rust/ownership/drop-check/drop-order-and-the-outlives-relationship.md) to match the
  [RFC](https://github.com/rust-lang/rfcs/blob/master/text/0769-sound-generic-drop.md).

## Misc

* Rust can now, with some coercion, [produce programs that run on
  Windows XP](https://github.com/rust-lang/rust/pull/26569), though XP is not considered a supported platform.
* Porting Rust on Windows from the GNU toolchain to MSVC continues
  ([1](https://github.com/rust-lang/rust/pull/26569), [2](https://github.com/rust-lang/rust/pull/26741), [3](https://github.com/rust-lang/rust/pull/26741), [4](https://github.com/rust-lang/rust/pull/27210)). It is still not
  recommended for use in 1.3, though should be fully-functional
  in the [64-bit 1.4 beta](https://static.rust-lang.org/dist/rust-beta-x86_64-pc-windows-msvc.msi).
* On Fedora-based systems installation will [properly configure the
  dynamic linker](https://github.com/rust-lang/rust-installer/pull/41).
* The compiler gained many new extended error descriptions, which can
  be accessed with the `--explain` flag.
* The `dropck` pass, which checks that destructors can't access
  destroyed values, [has been rewritten](https://github.com/rust-lang/rust/pull/27261). This fixes some
  soundness holes, and as such will cause some previously-compiling
  code to no longer build.
* `rustc` now uses [LLVM to write archive files where possible](https://github.com/rust-lang/rust/pull/26926).
  Eventually this will eliminate the compiler's dependency on the ar
  utility.
* Rust has [preliminary support for i686 FreeBSD](https://github.com/rust-lang/rust/pull/26959) (it has long
  supported FreeBSD on x86_64).
* The [`unused_mut`](https://github.com/rust-lang/rust/pull/26378), [`unconditional_recursion`](https://github.com/rust-lang/rust/pull/26783),
  [`improper_ctypes`](https://github.com/rust-lang/rust/pull/26583), and [`negate_unsigned`](https://github.com/rust-lang/rust/pull/27026) lints are
  more strict.
* If landing pads are disabled (with `-Z no-landing-pads`), [`panic!`
  will kill the process instead of leaking](https://github.com/rust-lang/rust/pull/27176).

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
