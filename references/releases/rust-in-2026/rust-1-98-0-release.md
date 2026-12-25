# Rust 1.98.0 (2026-08-20)

## Language

- [Allow shortening lifetime of `&mut` when unsize-coercing, even in an invariant position.](https://github.com/rust-lang/rust/pull/149219) For example, you can now coerce a `Cell<&'long mut i32>` to a `Cell<&'short mut dyn Send>`. Such shortenings were already previously allowed when coercing a `&mut` to a `&`, or coercing a `&` to a `&`.
- [Add deny-by-default `invalid_runtime_symbol_definitions` lint and warn-by-default `suspicious_runtime_symbol_definitions` lint](https://github.com/rust-lang/rust/pull/155521)
    - The lints currently specifically targets `core` runtime symbols like `memcmp`, `memset`, `strlen`, ... and is planned to be expanded in the next few releases.
- [Add warn-by-default `c_void_returns` lint to check `core::ffi::c_void` as a return type](https://github.com/rust-lang/rust/pull/156379)

## Platform Support

- [Add `powerpc64-unknown-linux-gnuelfv2` as Tier 3](https://github.com/rust-lang/rust/pull/144220)
- [Add `aarch64-unknown-linux-pauthtest` as Tier 3 target](https://github.com/rust-lang/rust/pull/155722)
- [Promote `thumbv7a-none-eabi` to Tier 2](https://github.com/rust-lang/rust/pull/155763)
- [Promote `thumbv7a-none-eabihf` to Tier 2](https://github.com/rust-lang/rust/pull/155763)
- [Promote `thumbv7r-none-eabi` to Tier 2](https://github.com/rust-lang/rust/pull/155763)
- [Promote `thumbv7r-none-eabihf` to Tier 2](https://github.com/rust-lang/rust/pull/155763)
- [Promote `thumbv8r-none-eabihf` to Tier 2](https://github.com/rust-lang/rust/pull/155763)

Refer to Rust's [platform support page](../../compiler/platform-support/target-lists/what-the-tiers-mean.md)
for more information on Rust's tiered platform support.

## Libraries

- [Change `Location<'_>` lifetime to `'static` in `Panic[Hook]Info`](https://github.com/rust-lang/rust/pull/146561)
- [Document panic in `RangeInclusive::from(legacy::RangeInclusive)`](https://github.com/rust-lang/rust/pull/155421)
- [Document that `ManuallyDrop`'s `Box` interaction has been fixed](https://github.com/rust-lang/rust/pull/155750)
- [Stabilize LoongArch CRC Intrinsics](https://github.com/rust-lang/rust/issues/156908)
- [The `derive` macro is available at `{core,std}::derive`.](https://github.com/rust-lang/rust/issues/154645) This was previously [unintentionally stabilized in 1.96](https://github.com/rust-lang/rust/issues/159856), but is now [explicitly accepted](https://github.com/rust-lang/rust/issues/154645) as a stabilized API.
  - Please note that the MSRV for `{core,std}::derive` will be 1.96, and not 1.98.

## Stabilized APIs

- [`str::substr_range`](../../core/primitive-types/str-type/slicing/substr-range.md)
- [`[T]::subslice_range`](../../core/primitive-types/slice-type/searching/subslice-range.md)
- [`core::fmt::NumBuffer`](../../core/fmt/num-buffer.md)
- [`<{integer}>::format_into`](../../core/primitive-types/integer-types/parsing-and-formatting/format-into.md)
- [`Send/Sync for std::process::CommandArgs`](../../std/process/command-args-struct.md)
- [`{fN}::algebraic_add`](../../core/primitive-types/float-types/algebraic-add-to-algebraic-div.md#algebraic_add)
- [`{fN}::algebraic_sub`](../../core/primitive-types/float-types/algebraic-add-to-algebraic-div.md#algebraic_sub)
- [`{fN}::algebraic_mul`](../../core/primitive-types/float-types/algebraic-add-to-algebraic-div.md#algebraic_mul)
- [`{fN}::algebraic_div`](../../core/primitive-types/float-types/algebraic-add-to-algebraic-div.md#algebraic_div)
- [`{fN}::algebraic_rem`](../../core/primitive-types/float-types/algebraic-rem.md#algebraic_rem)
- [`NonZero<{integer}>::from_str_radix`](../../core/num/non-zero-struct/integer-methods/from-str-radix.md)
- [`String::from_utf16le`](../../alloc/string/string-struct/construction/from-utf16le-and-from-utf16le-lossy.md#from_utf16le)
- [`String::from_utf16le_lossy`](../../alloc/string/string-struct/construction/from-utf16le-and-from-utf16le-lossy.md#from_utf16le_lossy)
- [`String::from_utf16be`](../../alloc/string/string-struct/construction/from-utf16be-and-from-utf16be-lossy.md#from_utf16be)
- [`String::from_utf16be_lossy`](../../alloc/string/string-struct/construction/from-utf16be-and-from-utf16be-lossy.md#from_utf16be_lossy)
- [`[T]::strip_circumfix`](../../core/primitive-types/slice-type/searching/strip-circumfix.md)
- [`str::strip_circumfix`](../../core/primitive-types/str-type/trimming/strip-prefix-strip-suffix-and-strip-circumfix.md#strip_circumfix)
- [`Atomic<T>::from_mut`](../../core/sync/atomic/atomic-struct/atomic-bool/get-mut-and-from-mut.md#from_mut)
- [`Atomic<T>::get_mut_slice`](../../core/sync/atomic/atomic-struct/atomic-bool/get-mut-slice-and-from-mut-slice.md#get_mut_slice)
- [`Atomic<T>::from_mut_slice`](../../core/sync/atomic/atomic-struct/atomic-bool/get-mut-slice-and-from-mut-slice.md#from_mut_slice)
- [`std::range::legacy`](../../core/range/legacy-module.md)
- [`bool::ok_or`](../../core/primitive-types/bool-type/ok-or-and-ok-or-else.md#ok_or)
- [`bool::ok_or_else`](../../core/primitive-types/bool-type/ok-or-and-ok-or-else.md#ok_or_else)
- [`Option::map_or_default`](../../core/option/option-enum/map-or-default.md)
- [`Result::map_or_default`](../../core/result/result-enum/map-or-map-or-else-and-map-or-default.md#map_or_default)
- [`Box::as_ptr`](../../alloc/boxed/box-struct/raw-pointers/as-ptr-and-as-mut-ptr.md#as_ptr)
- [`Box::as_mut_ptr`](../../alloc/boxed/box-struct/raw-pointers/as-ptr-and-as-mut-ptr.md#as_mut_ptr)
- [`Path::is_empty`](../../std/path/path-struct/is-empty.md)
- [`PathBuf::into_string`](../../std/path/path-buf-struct/into-os-string-and-into-string.md#into_string)
- [`arch::{arm,aarch64}::vdot*`: NEON dot product intrinsics](https://github.com/rust-lang/rust/issues/117224)

## Compatibility Notes

- [If fully elided, lifetime bounds of trait object types may now resolve differently or even get rejected in very specific niche scenarios](https://github.com/rust-lang/rust/pull/129543)
- [Error in more cases of ambiguous imports](https://github.com/rust-lang/rust/pull/145108)
- [Switch the destructors implementation for thread locals on Windows to use Fiber Local Storage (FLS)](https://github.com/rust-lang/rust/pull/148799)
- [Convert some cases of the `ambiguous_glob_imports` lint into a hard error](https://github.com/rust-lang/rust/pull/149195)
- [Where-bounds of the form `Type = Type` and `Type == Type` are no longer syntactically allowed](https://github.com/rust-lang/rust/pull/153513)
- [Ensure Send/Sync is not implemented for std::env::Vars{,Os}](https://github.com/rust-lang/rust/pull/155153)
- [Fix that in some attributes, arguments were not properly rejected](https://github.com/rust-lang/rust/pull/155193)
- [`repr(transparent)` is now more strict about which fields have "trivial" layout and hence can be ignored: `repr(C)` types, types with private fields, and `#[non_exhaustive]` types are no longer considered "trivial"](https://github.com/rust-lang/rust/pull/155299)
- [Correctly check whether types have equal size in `transmute()` when some `repr` attributes are involved.](https://github.com/rust-lang/rust/pull/155418)
- [More characters are escaped when printing strings and chars](https://github.com/rust-lang/rust/pull/155527)
- [Implement fast path for `derive(PartialOrd)` when deriving `Ord`](https://github.com/rust-lang/rust/pull/155598)
  This can break crates in practice where a type's PartialOrd and Ord impls were inconsistent with each other.
- [Add temporary scope to `assert_eq` and `assert_ne`](https://github.com/rust-lang/rust/pull/155739)
- Closed a hole in the pattern matching [structural equality](../../language/patterns/path-patterns.md#constant-patterns) check, preventing cases where a match of a constant would be allowed, despite disagreeing with a manually written `PartialEq` implementation, when a `derive(PartialEq)` implementation for that type also exists.
- [On Emscripten the WASM exception handling ABI is now unconditionally used](https://github.com/rust-lang/rust/pull/156928) The `-Zemscripten-wasm-eh=false` flag to switch back to JS exceptions has been removed.
- [The UNSAFE_CODE lint is now consistently emitted for all unsafe attributes](https://github.com/rust-lang/rust/pull/157201)
- [Solaris: remove `File::lock` implementation, it has the wrong semantics (return "unsupported" instead)](https://github.com/rust-lang/rust/pull/157509)
- [Windows-gnu targets now specify baseline tools versions](https://github.com/rust-lang/rust/pull/158020)
- [rustfmt now discovers module files that are defined in `cfg_select!`](https://github.com/rust-lang/rust/pull/158372)
  This may cause more code to be formatted which was previously ignored.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
