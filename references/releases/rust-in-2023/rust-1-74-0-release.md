# Rust 1.74.0 (2023-11-16)

## Language

- [Codify that `std::mem::Discriminant<T>` does not depend on any lifetimes in T](https://github.com/rust-lang/rust/pull/104299/)
- [Replace `private_in_public` lint with `private_interfaces` and `private_bounds` per RFC 2145.](https://github.com/rust-lang/rust/pull/113126/)
  Read more in [RFC 2145](https://rust-lang.github.io/rfcs/2145-type-privacy.html).
- [Allow explicit `#[repr(Rust)]`](https://github.com/rust-lang/rust/pull/114201/)
- [closure field capturing: don't depend on alignment of packed fields](https://github.com/rust-lang/rust/pull/115315/)
- [Enable MIR-based drop-tracking for `async` blocks](https://github.com/rust-lang/rust/pull/107421/)
- [Stabilize `impl_trait_projections`](https://github.com/rust-lang/rust/pull/115659)

## Compiler

- [stabilize combining +bundle and +whole-archive link modifiers](https://github.com/rust-lang/rust/pull/113301/)
- [Stabilize `PATH` option for `--print KIND=PATH`](https://github.com/rust-lang/rust/pull/114183/)
- [Enable ASAN/LSAN/TSAN for `*-apple-ios-macabi`](https://github.com/rust-lang/rust/pull/115644/)
- [Promote loongarch64-unknown-none* to Tier 2](https://github.com/rust-lang/rust/pull/115368/)
- [Add `i686-pc-windows-gnullvm` as a tier 3 target](https://github.com/rust-lang/rust/pull/115687/)

## Libraries

- [Implement `From<OwnedFd/Handle>` for ChildStdin/out/err](https://github.com/rust-lang/rust/pull/98704/)
- [Implement `From<{&,&mut} [T; N]>` for `Vec<T>` where `T: Clone`](https://github.com/rust-lang/rust/pull/111278/)
- [impl Step for IP addresses](https://github.com/rust-lang/rust/pull/113748/)
- [Implement `From<[T; N]>` for `Rc<[T]>` and `Arc<[T]>`](https://github.com/rust-lang/rust/pull/114041/)
- [`impl TryFrom<char> for u16`](https://github.com/rust-lang/rust/pull/114065/)
- [Stabilize `io_error_other` feature](https://github.com/rust-lang/rust/pull/115453/)
- [Stabilize the `Saturating` type](https://github.com/rust-lang/rust/pull/115477/)
- [Stabilize const_transmute_copy](https://github.com/rust-lang/rust/pull/115520/)

## Stabilized APIs

- [`core::num::Saturating`](../../core/num/saturating-struct/saturating-struct.md)
- [`impl From<io::Stdout> for std::process::Stdio`](../../std/process/stdio-struct/stdio-struct.md)
- [`impl From<io::Stderr> for std::process::Stdio`](../../std/process/stdio-struct/stdio-struct.md)
- [`impl From<OwnedHandle> for std::process::Child{Stdin, Stdout, Stderr}`](../../std/process/child-stderr-struct.md)
- [`impl From<OwnedFd> for std::process::Child{Stdin, Stdout, Stderr}`](../../std/process/child-stderr-struct.md)
- [`std::ffi::OsString::from_encoded_bytes_unchecked`](../../std/ffi/os-str/os-string-struct/encoded-bytes.md#from_encoded_bytes_unchecked)
- [`std::ffi::OsString::into_encoded_bytes`](../../std/ffi/os-str/os-string-struct/encoded-bytes.md#into_encoded_bytes)
- [`std::ffi::OsStr::from_encoded_bytes_unchecked`](../../std/ffi/os-str/os-str-struct/encoded-bytes.md#from_encoded_bytes_unchecked)
- [`std::ffi::OsStr::as_encoded_bytes`](../../std/ffi/os-str/os-str-struct/encoded-bytes.md#as_encoded_bytes)
- [`std::io::Error::other`](../../alloc/io/error-new-and-error-other.md#other)
- [`impl TryFrom<char> for u16`](../../core/primitive-types/integer-types/unsigned-types.md)
- [`impl<T: Clone, const N: usize> From<&[T; N]> for Vec<T>`](../../alloc/vec/vec-struct/vec-struct.md)
- [`impl<T: Clone, const N: usize> From<&mut [T; N]> for Vec<T>`](../../alloc/vec/vec-struct/vec-struct.md)
- [`impl<T, const N: usize> From<[T; N]> for Arc<[T]>`](../../alloc/sync/arc-struct/arc-struct.md)
- [`impl<T, const N: usize> From<[T; N]> for Rc<[T]>`](../../alloc/rc/rc-struct/rc-struct.md)

These APIs are now stable in const contexts:

- [`core::mem::transmute_copy`](../../core/mem/transmute-copy-function.md)
- [`str::is_ascii`](../../core/primitive-types/str-type/ascii-and-case/is-ascii-as-ascii-and-as-ascii-unchecked.md#is_ascii)
- [`[u8]::is_ascii`](../../core/primitive-types/slice-type/ascii-and-utf8/is-ascii-as-ascii-and-as-ascii-unchecked.md#is_ascii)

## Cargo

- [In `Cargo.toml`, stabilize `[lints]`](https://github.com/rust-lang/cargo/pull/12648/)
- [Stabilize credential-process and registry-auth](https://github.com/rust-lang/cargo/pull/12649/)
- [Stabilize `--keep-going` build flag](https://github.com/rust-lang/cargo/pull/12568/)
- [Add styling to `--help` output](https://github.com/rust-lang/cargo/pull/12578/)
- [For `cargo clean`, add `--dry-run` flag and summary line at the end](https://github.com/rust-lang/cargo/pull/12638)
- [For `cargo update`, make `--package` more convenient by being positional](https://github.com/rust-lang/cargo/pull/12545/)
- [For `cargo update`, clarify meaning of --aggressive as --recursive](https://github.com/rust-lang/cargo/pull/12544/)
- [Add '-n' as an alias for `--dry-run`](https://github.com/rust-lang/cargo/pull/12660/)
- [Allow version-prefixes in pkgid's (e.g. `--package` flags) to resolve ambiguities](https://github.com/rust-lang/cargo/pull/12614/)
- [In `.cargo/config.toml`, merge lists in precedence order](https://github.com/rust-lang/cargo/pull/12515/)
- [Add support for `target.'cfg(..)'.linker`](https://github.com/rust-lang/cargo/pull/12535/)

## Rustdoc

- [Add warning block support in rustdoc](https://github.com/rust-lang/rust/pull/106561/)
- [rustdoc-search: add support for type parameters](https://github.com/rust-lang/rust/pull/112725/)
- [rustdoc: show inner enum and struct in type definition for concrete type](https://github.com/rust-lang/rust/pull/114855/)

## Compatibility Notes

- [Raise minimum supported Apple OS versions](https://github.com/rust-lang/rust/pull/104385/)
- [make Cell::swap panic if the Cells partially overlap](https://github.com/rust-lang/rust/pull/114795/)
- [Reject invalid crate names in `--extern`](https://github.com/rust-lang/rust/pull/116001/)
- [Don't resolve generic impls that may be shadowed by dyn built-in impls](https://github.com/rust-lang/rust/pull/114941/)
- [The new `impl From<{&,&mut} [T; N]> for Vec<T>` is known to cause some inference failures with overly-generic code.](https://github.com/rust-lang/rust/issues/117054) In those examples using the `tui` crate, the combination of `AsRef<_>` and `Into<Vec>` leaves the middle type ambiguous, and the new `impl` adds another possibility, so it now requires an explicit type annotation.

## Internal Changes

[Internal changes improve performance, not public interfaces](../rust-in-2022/rust-1-65-0-release.md#internal-changes).

None this cycle.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
