# Rust 1.90.0 (2025-09-18)

## Language

- [Split up the `unknown_or_malformed_diagnostic_attributes` lint](https://github.com/rust-lang/rust/pull/140717). This lint has been split up into four finer-grained lints, with `unknown_or_malformed_diagnostic_attributes` now being the lint group that contains these lints:
    1. `unknown_diagnostic_attributes`: unknown to the current compiler
    2. `misplaced_diagnostic_attributes`: placed on the wrong item
    3. `malformed_diagnostic_attributes`: malformed attribute syntax or options
    4. `malformed_diagnostic_format_literals`: malformed format string literal
- [Allow constants whose final value has references to mutable/external memory, but reject such constants as patterns](https://github.com/rust-lang/rust/pull/140942)
- [Allow volatile access to non-Rust memory, including address 0](https://github.com/rust-lang/rust/pull/141260)

## Compiler

- [Use `lld` by default on `x86_64-unknown-linux-gnu`](https://github.com/rust-lang/rust/pull/140525).
- [Tier 3 `musl` targets now link dynamically by default](https://github.com/rust-lang/rust/pull/144410). Affected targets:
    - `mips64-unknown-linux-muslabi64`
    - `powerpc64-unknown-linux-musl`
    - `powerpc-unknown-linux-musl`
    - `powerpc-unknown-linux-muslspe`
    - `riscv32gc-unknown-linux-musl`
    - `s390x-unknown-linux-musl`
    - `thumbv7neon-unknown-linux-musleabihf`

## Platform Support

- [Demote `x86_64-apple-darwin` to Tier 2 with host tools](https://github.com/rust-lang/rust/pull/145252)

Refer to Rust's [platform support page](../../compiler/platform-support/target-lists/what-the-tiers-mean.md)
for more information on Rust's tiered platform support.

## Libraries

- [Stabilize `u*::{checked,overflowing,saturating,wrapping}_sub_signed`](https://github.com/rust-lang/rust/issues/126043)
- [Allow comparisons between `CStr`, `CString`, and `Cow<CStr>`](https://github.com/rust-lang/rust/pull/137268)
- [Remove some unsized tuple impls since unsized tuples can't be constructed](https://github.com/rust-lang/rust/pull/138340)
- [Set `MSG_NOSIGNAL` for `UnixStream`](https://github.com/rust-lang/rust/pull/140005)
- [`proc_macro::Ident::new` now supports `$crate`.](https://github.com/rust-lang/rust/pull/141996)
- [Guarantee the pointer returned from `Thread::into_raw` has at least 8 bytes of alignment](https://github.com/rust-lang/rust/pull/143859)

## Stabilized APIs

- [`u{n}::checked_sub_signed`](../../core/primitive-types/integer-types/arithmetic/checked-sub-signed-and-overflowing-sub-signed.md#checked_sub_signed)
- [`u{n}::overflowing_sub_signed`](../../core/primitive-types/integer-types/arithmetic/checked-sub-signed-and-overflowing-sub-signed.md#overflowing_sub_signed)
- [`u{n}::saturating_sub_signed`](../../core/primitive-types/integer-types/arithmetic/saturating-sub-signed-and-wrapping-sub-signed.md#saturating_sub_signed)
- [`u{n}::wrapping_sub_signed`](../../core/primitive-types/integer-types/arithmetic/saturating-sub-signed-and-wrapping-sub-signed.md#wrapping_sub_signed)
- [`impl Copy for IntErrorKind`](../../core/num/int-error-kind-enum.md)
- [`impl Hash for IntErrorKind`](../../core/num/int-error-kind-enum.md)
- [`impl PartialEq<&CStr> for CStr`](../../core/ffi/cstr-struct/cstr-struct.md)
- [`impl PartialEq<CString> for CStr`](../../core/ffi/cstr-struct/cstr-struct.md)
- [`impl PartialEq<Cow<CStr>> for CStr`](../../core/ffi/cstr-struct/cstr-struct.md)
- [`impl PartialEq<&CStr> for CString`](../../alloc/ffi-c-str/cstring-struct/cstring-struct.md)
- [`impl PartialEq<CStr> for CString`](../../alloc/ffi-c-str/cstring-struct/cstring-struct.md)
- [`impl PartialEq<Cow<CStr>> for CString`](../../alloc/ffi-c-str/cstring-struct/cstring-struct.md)
- [`impl PartialEq<&CStr> for Cow<CStr>`](../../alloc/cow-enum/cow-enum.md)
- [`impl PartialEq<CStr> for Cow<CStr>`](../../alloc/cow-enum/cow-enum.md)
- [`impl PartialEq<CString> for Cow<CStr>`](../../alloc/cow-enum/cow-enum.md)

These previously stable APIs are now stable in const contexts:

- [`<[T]>::reverse`](../../core/primitive-types/slice-type/rearranging/reverse.md)
- [`f32::floor`](../../std/primitive-types/float-types/floor-and-ceil.md#floor)
- [`f32::ceil`](../../std/primitive-types/float-types/floor-and-ceil.md#ceil)
- [`f32::trunc`](../../std/primitive-types/float-types/trunc-and-fract.md#trunc)
- [`f32::fract`](../../std/primitive-types/float-types/trunc-and-fract.md#fract)
- [`f32::round`](../../std/primitive-types/float-types/round-and-round-ties-even.md#round)
- [`f32::round_ties_even`](../../std/primitive-types/float-types/round-and-round-ties-even.md#round_ties_even)
- [`f64::floor`](../../std/primitive-types/float-types/floor-and-ceil.md#floor)
- [`f64::ceil`](../../std/primitive-types/float-types/floor-and-ceil.md#ceil)
- [`f64::trunc`](../../std/primitive-types/float-types/trunc-and-fract.md#trunc)
- [`f64::fract`](../../std/primitive-types/float-types/trunc-and-fract.md#fract)
- [`f64::round`](../../std/primitive-types/float-types/round-and-round-ties-even.md#round)
- [`f64::round_ties_even`](../../std/primitive-types/float-types/round-and-round-ties-even.md#round_ties_even)

## Cargo

- [Add `http.proxy-cainfo` config for proxy certs](https://github.com/rust-lang/cargo/pull/15374/)
- [Use `gix` for `cargo package`](https://github.com/rust-lang/cargo/pull/15534/)
- [feat(publish): Stabilize multi-package publishing](https://github.com/rust-lang/cargo/pull/15636/)

## Rustdoc

- [Add ways to collapse all impl blocks](https://github.com/rust-lang/rust/pull/141663). Previously the "Summary" button and "-" keyboard shortcut would never collapse `impl` blocks, now they do when shift is held
- [Display unsafe attributes with `unsafe()` wrappers](https://github.com/rust-lang/rust/pull/143662)

## Compatibility Notes

- [Use `lld` by default on `x86_64-unknown-linux-gnu`](https://github.com/rust-lang/rust/pull/140525).
  See also <https://blog.rust-lang.org/2025/09/01/rust-lld-on-1.90.0-stable/>.
- [Make `core::iter::Fuse`'s `Default` impl construct `I::default()` internally as promised in the docs instead of always being empty](https://github.com/rust-lang/rust/pull/140985)
- [Set `MSG_NOSIGNAL` for `UnixStream`](https://github.com/rust-lang/rust/pull/140005)
  This may change program behavior but results in the same behavior as other primitives (e.g., stdout, network sockets).
  Programs relying on signals to terminate them should update handling of sockets to handle errors on write by exiting.
- [On Unix `std::env::home_dir` will use the fallback if the `HOME` environment variable is empty](https://github.com/rust-lang/rust/pull/141840)
- We now [reject unsupported `extern "{abi}"`s consistently in all positions](https://github.com/rust-lang/rust/pull/142134). This primarily affects the use of implementing traits on an `extern "{abi}"` function pointer, like `extern "stdcall" fn()`, on a platform that doesn't support that, like aarch64-unknown-linux-gnu. Direct usage of these unsupported ABI strings by declaring or defining functions was already rejected, so this is only a change for consistency.
- [const-eval: error when initializing a static writes to that static](https://github.com/rust-lang/rust/pull/143084)
- [Check that the `proc_macro_derive` macro has correct arguments when applied to the crate root](https://github.com/rust-lang/rust/pull/143607)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
