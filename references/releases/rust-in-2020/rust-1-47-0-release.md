# Rust 1.47.0 (2020-10-08)

## Language

- [Closures will now warn when not used.](https://github.com/rust-lang/rust/pull/74869/)

## Compiler

- [Stabilized the `-C control-flow-guard` codegen option](https://github.com/rust-lang/rust/pull/73893/), which enables
  [Control Flow Guard](https://docs.microsoft.com/en-us/windows/win32/secbp/control-flow-guard) for Windows platforms, and is ignored on other
  platforms.
- [Upgraded to LLVM 11.](https://github.com/rust-lang/rust/pull/73526/)
- [Added tier 3\* support for the `thumbv4t-none-eabi` target.](https://github.com/rust-lang/rust/pull/74419/)
- [Upgrade the FreeBSD toolchain to version 11.4](https://github.com/rust-lang/rust/pull/75204/)
- [`RUST_BACKTRACE`'s output is now more compact.](https://github.com/rust-lang/rust/pull/75048/)

\* Refer to Rust's [platform support page](../../compiler/platform-support/target-lists/what-the-tiers-mean.md) for more
information on Rust's tiered platform support.

## Libraries

- [`CStr` now implements `Index<RangeFrom<usize>>`.](https://github.com/rust-lang/rust/pull/74021/)
- [Traits in `std`/`core` are now implemented for arrays of any length, not just
  those of length less than 33.](https://github.com/rust-lang/rust/pull/74060/)
- [`ops::RangeFull` and `ops::Range` now implement Default.](https://github.com/rust-lang/rust/pull/73197/)
- [`panic::Location` now implements `Copy`, `Clone`, `Eq`, `Hash`, `Ord`,
  `PartialEq`, and `PartialOrd`.](https://github.com/rust-lang/rust/pull/73583/)

## Stabilized APIs

- [`Ident::new_raw`](../../compiler-crates/proc-macro/ident-new-raw-span-and-display.md#new_raw)
- [`Range::is_empty`](../../core/ops/ranges/range-struct/is-empty.md)
- [`RangeInclusive::is_empty`](../../core/ops/ranges/range-inclusive-struct/is-empty.md)
- [`Result::as_deref`](../../core/result/result-enum/as-deref-and-as-deref-mut.md#as_deref)
- [`Result::as_deref_mut`](../../core/result/result-enum/as-deref-and-as-deref-mut.md#as_deref_mut)
- [`Vec::leak`](../../alloc/vec/vec-struct/conversions/leak.md)
- [`pointer::offset_from`](../../core/primitive-types/pointer-type/arithmetic/offset-from-on-const-pointers.md)
- [`f32::TAU`](../../core/f32/consts/pi-tau-and-fractions-of-pi.md)
- [`f64::TAU`](../../core/f64/consts/pi-tau-and-fractions-of-pi.md)

The following previously stable APIs have now been made const.

- [The `new` method for all `NonZero` integers.](https://github.com/rust-lang/rust/pull/73858/)
- [The `checked_add`,`checked_sub`,`checked_mul`,`checked_neg`, `checked_shl`,
  `checked_shr`, `saturating_add`, `saturating_sub`, and `saturating_mul`
  methods for all integers.](https://github.com/rust-lang/rust/pull/73858/)
- [The `checked_abs`, `saturating_abs`, `saturating_neg`, and `signum`  for all
  signed integers.](https://github.com/rust-lang/rust/pull/73858/)
- [The `is_ascii_alphabetic`, `is_ascii_uppercase`, `is_ascii_lowercase`,
  `is_ascii_alphanumeric`, `is_ascii_digit`, `is_ascii_hexdigit`,
  `is_ascii_punctuation`, `is_ascii_graphic`, `is_ascii_whitespace`, and
  `is_ascii_control` methods for `char` and `u8`.](https://github.com/rust-lang/rust/pull/73858/)

## Cargo

- [`build-dependencies` are now built with opt-level 0 by default.](https://github.com/rust-lang/cargo/pull/8500/)
  You can override this by setting the following in your `Cargo.toml`.
  ```toml
  [profile.release.build-override]
  opt-level = 3
  ```
- [`cargo-help` will now display man pages for commands rather just the
  `--help` text.](https://github.com/rust-lang/cargo/pull/8456/)
- [`cargo-metadata` now emits a `test` field indicating if a target has
  tests enabled.](https://github.com/rust-lang/cargo/pull/8478/)
- [`workspace.default-members` now respects `workspace.exclude`.](https://github.com/rust-lang/cargo/pull/8485/)
- [`cargo-publish` will now use an alternative registry by default if it's the
  only registry specified in `package.publish`.](https://github.com/rust-lang/cargo/pull/8571/)

## Misc

- [Added a help button beside Rustdoc's searchbar that explains rustdoc's
  type based search.](https://github.com/rust-lang/rust/pull/75366/)
- [Added the Ayu theme to rustdoc.](https://github.com/rust-lang/rust/pull/71237/)

## Compatibility Notes

- [Bumped the minimum supported Emscripten version to 1.39.20.](https://github.com/rust-lang/rust/pull/75716/)
- [Fixed a regression parsing `{} && false` in tail expressions.](https://github.com/rust-lang/rust/pull/74650/)
- [Added changes to how proc-macros are expanded in `macro_rules!` that should
  help to preserve more span information.](https://github.com/rust-lang/rust/pull/73084/) These changes may cause
  compilation errors if your macro was unhygenic or didn't correctly handle
  `Delimiter::None`.
- [Moved support for the CloudABI target to tier 3.](https://github.com/rust-lang/rust/pull/75568/)
- [`linux-gnu` targets now require minimum kernel 2.6.32 and glibc 2.11.](https://github.com/rust-lang/rust/pull/74163/)
- [Added the `rustc-docs` component.](https://github.com/rust-lang/rust/pull/75560/) This allows you to install
  and read the documentation for the compiler internal APIs. (Currently only
  available for `x86_64-unknown-linux-gnu`.)

## Internal Only

- [Improved default settings for bootstrapping in `x.py`.](https://github.com/rust-lang/rust/pull/73964/) You can read details about this change in the ["Changes to `x.py` defaults"](https://blog.rust-lang.org/inside-rust/2020/08/30/changes-to-x-py-defaults.html) post on the Inside Rust blog.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
