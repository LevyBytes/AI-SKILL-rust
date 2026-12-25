# Rust 1.58.0 (2022-01-13)

## Language

- [Format strings can now capture arguments simply by writing `{ident}` in the string.](https://github.com/rust-lang/rust/pull/90473/) This works in all macros accepting format strings. Support for this in `panic!` (`panic!("{ident}")`) requires the 2021 edition; panic invocations in previous editions that appear to be trying to use this will result in a warning lint about not having the intended effect.
- [`*const T` pointers can now be dereferenced in const contexts.](https://github.com/rust-lang/rust/pull/89551/)
- [The rules for when a generic struct implements `Unsize` have been relaxed.](https://github.com/rust-lang/rust/pull/90417/)

## Compiler

- [Add LLVM CFI support to the Rust compiler](https://github.com/rust-lang/rust/pull/89652/)
- [Stabilize -Z strip as -C strip](https://github.com/rust-lang/rust/pull/90058/). Note that while release builds already don't add debug symbols for the code you compile, the compiled standard library that ships with Rust includes debug symbols, so you may want to use the `strip` option to remove these symbols to produce smaller release binaries. Note that this release only includes support in rustc, not directly in cargo.
- [Add support for LLVM coverage mapping format versions 5 and 6](https://github.com/rust-lang/rust/pull/91207/)
- [Emit LLVM optimization remarks when enabled with `-Cremark`](https://github.com/rust-lang/rust/pull/90833/)
- [Update the minimum external LLVM to 12](https://github.com/rust-lang/rust/pull/90175/)
- [Add `x86_64-unknown-none` at Tier 3*](https://github.com/rust-lang/rust/pull/89062/)
- [Build musl dist artifacts with debuginfo enabled](https://github.com/rust-lang/rust/pull/90733/). When building release binaries using musl, you may want to use the newly stabilized strip option to remove these debug symbols, reducing the size of your binaries.
- [Don't abort compilation after giving a lint error](https://github.com/rust-lang/rust/pull/87337/)
- [Error messages point at the source of trait bound obligations in more places](https://github.com/rust-lang/rust/pull/89580/)

\* Refer to Rust's [platform support page](../../compiler/platform-support/target-lists/what-the-tiers-mean.md) for more
   information on Rust's tiered platform support.

## Libraries

- [All remaining functions in the standard library have `#[must_use]` annotations where appropriate](https://github.com/rust-lang/rust/issues/89692/), producing a warning when ignoring their return value. This helps catch mistakes such as expecting a function to mutate a value in place rather than return a new value.
- [Paths are automatically canonicalized on Windows for operations that support it](https://github.com/rust-lang/rust/pull/89174/)
- [Re-enable debug checks for `copy` and `copy_nonoverlapping`](https://github.com/rust-lang/rust/pull/90041/)
- [Implement `RefUnwindSafe` for `Rc<T>`](https://github.com/rust-lang/rust/pull/87467/)
- [Make RSplit\<T, P>: Clone not require T: Clone](https://github.com/rust-lang/rust/pull/90117/)
- [Implement `Termination` for `Result<Infallible, E>`](https://github.com/rust-lang/rust/pull/88601/). This allows writing `fn main() -> Result<Infallible, ErrorType>`, for a program whose successful exits never involve returning from `main` (for instance, a program that calls `exit`, or that uses `exec` to run another program).

## Stabilized APIs

- [`Metadata::is_symlink`](../../std/fs/metadata-struct/is-symlink.md)
- [`Path::is_symlink`](../../std/path/path-struct/filesystem-queries/is-symlink.md)
- [`{integer}::saturating_div`](../../core/primitive-types/integer-types/division/saturating-div.md)
- [`Option::unwrap_unchecked`](../../core/option/option-enum/unwrap-unchecked.md)
- [`Result::unwrap_unchecked`](../../core/result/result-enum/unwrap-unchecked-and-unwrap-err-unchecked.md#unwrap_unchecked)
- [`Result::unwrap_err_unchecked`](../../core/result/result-enum/unwrap-unchecked-and-unwrap-err-unchecked.md#unwrap_err_unchecked)
- [`File::options`](../../std/fs/file-struct/options.md)

These APIs are now usable in const contexts:

- [`Duration::new`](../../core/duration-struct/new.md)
- [`Duration::checked_add`](../../core/duration-struct/checked-add-and-saturating-add.md#checked_add)
- [`Duration::saturating_add`](../../core/duration-struct/checked-add-and-saturating-add.md#saturating_add)
- [`Duration::checked_sub`](../../core/duration-struct/checked-sub-and-saturating-sub.md#checked_sub)
- [`Duration::saturating_sub`](../../core/duration-struct/checked-sub-and-saturating-sub.md#saturating_sub)
- [`Duration::checked_mul`](../../core/duration-struct/checked-mul-and-saturating-mul.md#checked_mul)
- [`Duration::saturating_mul`](../../core/duration-struct/checked-mul-and-saturating-mul.md#saturating_mul)
- [`Duration::checked_div`](../../core/duration-struct/checked-div.md)

## Cargo

- [Add --message-format for install command](https://github.com/rust-lang/cargo/pull/10107/)
- [Warn when alias shadows external subcommand](https://github.com/rust-lang/cargo/pull/10082/)

## Rustdoc

- [Show all Deref implementations recursively in rustdoc](https://github.com/rust-lang/rust/pull/90183/)
- [Use computed visibility in rustdoc](https://github.com/rust-lang/rust/pull/88447/)

## Compatibility Notes

- [Try all stable method candidates first before trying unstable ones](https://github.com/rust-lang/rust/pull/90329/). This change ensures that adding new nightly-only methods to the Rust standard library will not break code invoking methods of the same name from traits outside the standard library.
- Windows: [`std::process::Command` will no longer search the current directory for executables.](https://github.com/rust-lang/rust/pull/87704/)
- [All proc-macro backward-compatibility lints are now deny-by-default.](https://github.com/rust-lang/rust/pull/88041/)
- [proc_macro: Append .0 to unsuffixed float if it would otherwise become int token](https://github.com/rust-lang/rust/pull/90297/)
- [Refactor weak symbols in std::sys::unix](https://github.com/rust-lang/rust/pull/90846/). This optimizes accesses to glibc functions, by avoiding the use of dlopen. This does not increase the [minimum expected version of glibc](../../compiler/platform-support/target-lists/what-the-tiers-mean.md). However, software distributions that use symbol versions to detect library dependencies, and which take weak symbols into account in that analysis, may detect rust binaries as requiring newer versions of glibc.
- [rustdoc now rejects some unexpected semicolons in doctests](https://github.com/rust-lang/rust/pull/91026/)

## Internal Changes

These changes provide no direct user facing benefits, but represent significant
improvements to the internals and overall performance of rustc
and related tools.

- [Implement coherence checks for negative trait impls](https://github.com/rust-lang/rust/pull/90104/)
- [Add rustc lint, warning when iterating over hashmaps](https://github.com/rust-lang/rust/pull/89558/)
- [Optimize live point computation](https://github.com/rust-lang/rust/pull/90491/)
- [Enable verification for 1/32nd of queries loaded from disk](https://github.com/rust-lang/rust/pull/90361/)
- [Implement version of normalize_erasing_regions that allows for normalization failure](https://github.com/rust-lang/rust/pull/91255/)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
