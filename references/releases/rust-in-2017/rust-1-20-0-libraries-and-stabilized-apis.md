# Rust 1.20.0 (2017-08-31): Libraries and Stabilized APIs

## Libraries

- [Relaxed Debug constraints on `{HashMap,BTreeMap}::{Keys,Values}`.](https://github.com/rust-lang/rust/pull/42854)
- [Impl `PartialEq`, `Eq`, `PartialOrd`, `Ord`, `Debug`, `Hash` for unsized
  tuples.](https://github.com/rust-lang/rust/pull/43011)
- [Impl `fmt::{Display, Debug}` for `Ref`, `RefMut`, `MutexGuard`,
  `RwLockReadGuard`, `RwLockWriteGuard`](https://github.com/rust-lang/rust/pull/42822)
- [Impl `Clone` for `DefaultHasher`.](https://github.com/rust-lang/rust/pull/42799)
- [Impl `Sync` for `SyncSender`.](https://github.com/rust-lang/rust/pull/42397)
- [Impl `FromStr` for `char`](https://github.com/rust-lang/rust/pull/42271)
- [Fixed how `{f32, f64}::{is_sign_negative, is_sign_positive}` handles
  NaN.](https://github.com/rust-lang/rust/pull/42431)
- [allow messages in the `unimplemented!()` macro.](https://github.com/rust-lang/rust/pull/42155)
  ie. `unimplemented!("Waiting for 1.21 to be stable")`
- [`pub(restricted)` is now supported in the `thread_local!` macro.](https://github.com/rust-lang/rust/pull/43185)
- [Upgrade to Unicode 10.0.0](https://github.com/rust-lang/rust/pull/42999)
- [Reimplemented `{f32, f64}::{min, max}` in Rust instead of using CMath.](https://github.com/rust-lang/rust/pull/42430)
- [Skip the main thread's manual stack guard on Linux](https://github.com/rust-lang/rust/pull/43072)
- [Iterator::nth for `ops::{Range, RangeFrom}` is now done in *O*(1) time](https://github.com/rust-lang/rust/pull/43077)
- [`#[repr(align(N))]` attribute max number is now 2^31 - 1.](https://github.com/rust-lang/rust/pull/43097) This was
  previously 2^15.
- [`{OsStr, Path}::Display` now avoids allocations where possible](https://github.com/rust-lang/rust/pull/42613)

## Stabilized APIs

- [`CStr::into_c_string`](../../alloc/ffi-c-str/into-c-string.md)
- [`CString::as_c_str`](../../alloc/ffi-c-str/cstring-struct/as-c-str-and-into-boxed-c-str.md#as_c_str)
- [`CString::into_boxed_c_str`](../../alloc/ffi-c-str/cstring-struct/as-c-str-and-into-boxed-c-str.md#into_boxed_c_str)
- [`Chain::get_mut`](../../core/io/chain-wrapped-readers.md#get_mut)
- [`Chain::get_ref`](../../core/io/chain-wrapped-readers.md#get_ref)
- [`Chain::into_inner`](../../core/io/chain-wrapped-readers.md#into_inner)
- [`Option::get_or_insert_with`](../../core/option/option-enum/get-or-insert.md#get_or_insert_with)
- [`Option::get_or_insert`](../../core/option/option-enum/get-or-insert.md#get_or_insert)
- [`OsStr::into_os_string`](../../std/ffi/os-str/os-str-struct/to-os-string-and-into-os-string.md#into_os_string)
- [`OsString::into_boxed_os_str`](../../std/ffi/os-str/os-string-struct/into-boxed-os-str.md)
- [`Take::get_mut`](../../core/io/take-struct/wrapped-reader.md#get_mut)
- [`Take::get_ref`](../../core/io/take-struct/wrapped-reader.md#get_ref)
- [`Utf8Error::error_len`](../../core/str/utf8-error-valid-up-to-and-error-len.md#error_len)
- [`char::EscapeDebug`](../../core/char/escape-unicode-escape-default-and-escape-debug.md)
- [`char::escape_debug`](../../core/primitive-types/char-type/escaping/escape-debug.md)
- [`compile_error!`](../../core/macros/compile-error-macro.md)
- [`f32::from_bits`](../../core/primitive-types/float-types/conversion/from-bits-f16-to-f32.md#from_bits)
- [`f32::to_bits`](../../core/primitive-types/float-types/conversion/to-bits-f16-to-f64.md#to_bits)
- [`f64::from_bits`](../../core/primitive-types/float-types/conversion/from-bits-f64-to-f128.md#from_bits)
- [`f64::to_bits`](../../core/primitive-types/float-types/conversion/to-bits-f16-to-f64.md#to_bits)
- [`mem::ManuallyDrop`](https://doc.rust-lang.org/std/mem/union.ManuallyDrop.html)
- [`slice::sort_unstable_by_key`](../../core/primitive-types/slice-type/sorting/sort-unstable-by-key.md)
- [`slice::sort_unstable_by`](../../core/primitive-types/slice-type/sorting/sort-unstable-by.md)
- [`slice::sort_unstable`](../../core/primitive-types/slice-type/sorting/sort-unstable.md)
- [`str::from_boxed_utf8_unchecked`](../../alloc/str/str-module.md)
- [`str::as_bytes_mut`](../../core/primitive-types/str-type/utf8-and-bytes/as-bytes-and-as-bytes-mut.md#as_bytes_mut)
- [`str::as_bytes_mut`](../../core/primitive-types/str-type/utf8-and-bytes/as-bytes-and-as-bytes-mut.md#as_bytes_mut)
- [`str::from_utf8_mut`](../../core/str/from-utf8-mut-function.md)
- [`str::from_utf8_unchecked_mut`](../../core/str/from-utf8-unchecked-and-unchecked-mut-functions.md)
- [`str::get_mut`](../../core/primitive-types/str-type/slicing/get-and-get-mut.md#get_mut)
- [`str::get_unchecked_mut`](../../core/primitive-types/str-type/slicing/get-unchecked-and-get-unchecked-mut.md#get_unchecked_mut)
- [`str::get_unchecked`](../../core/primitive-types/str-type/slicing/get-unchecked-and-get-unchecked-mut.md#get_unchecked)
- [`str::get`](../../core/primitive-types/str-type/slicing/get-and-get-mut.md#get)
- [`str::into_boxed_bytes`](../../alloc/str/into-string-and-into-boxed-bytes.md#into_boxed_bytes)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
