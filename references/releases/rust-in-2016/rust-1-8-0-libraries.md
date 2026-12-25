# Rust 1.8.0 (2016-04-14): Libraries

* Stabilized APIs:
  * [`str::encode_utf16`](../../core/primitive-types/str-type/utf8-and-bytes/encode-utf16.md) (renamed from `utf16_units`)
  * [`str::EncodeUtf16`](../../core/str/encode-utf16-struct.md) (renamed from `Utf16Units`)
  * [`Ref::map`](../../core/cell/ref-struct/map.md)
  * [`RefMut::map`](../../core/cell/ref-mut-struct/map.md)
  * [`ptr::drop_in_place`](../../core/ptr/drop-in-place-function.md)
  * [`time::Instant`](../../std/time/instant-struct/instant-struct.md)
  * [`time::SystemTime`](../../std/time/system-time-struct/system-time-struct.md)
  * [`Instant::now`](../../std/time/instant-struct/now-and-elapsed.md#now)
  * [`Instant::duration_since`](../../std/time/instant-struct/duration-since-with-checked-and-saturating-forms.md#duration_since) (renamed from `duration_from_earlier`)
  * [`Instant::elapsed`](../../std/time/instant-struct/now-and-elapsed.md#elapsed)
  * [`SystemTime::now`](../../std/time/system-time-struct/now-and-elapsed.md#now)
  * [`SystemTime::duration_since`](../../std/time/system-time-struct/duration-since-and-saturating-duration-since.md#duration_since) (renamed from `duration_from_earlier`)
  * [`SystemTime::elapsed`](../../std/time/system-time-struct/now-and-elapsed.md#elapsed)
  * Various `Add`/`Sub` impls for `Time` and `SystemTime`
  * [`SystemTimeError`](../../std/time/system-time-error-struct.md)
  * [`SystemTimeError::duration`](../../std/time/system-time-error-struct.md#duration)
  * Various impls for `SystemTimeError`
  * [`UNIX_EPOCH`](../../std/time/unix-epoch-constant.md)
  * [`AddAssign`](../../core/ops/arithmetic-operators/add-assign-trait.md), [`SubAssign`](../../core/ops/arithmetic-operators/sub-assign-trait.md), [`MulAssign`](../../core/ops/arithmetic-operators/mul-assign-trait.md), [`DivAssign`](../../core/ops/arithmetic-operators/div-assign-trait.md),
    [`RemAssign`](../../core/ops/arithmetic-operators/rem-assign-trait.md), [`BitAndAssign`](../../core/ops/bitwise-operators/bit-and-assign-trait.md), [`BitOrAssign`](../../core/ops/bitwise-operators/bit-orassign-trait.md),
    [`BitXorAssign`](../../core/ops/bitwise-operators/bit-xor-assign-trait.md), [`ShlAssign`](../../core/ops/bitwise-operators/shl-assign-trait.md), [`ShrAssign`](../../core/ops/bitwise-operators/shr-assign-trait.md).
* [The `write!` and `writeln!` macros correctly emit errors if any of
  their arguments can't be formatted](https://github.com/rust-lang/rust/pull/31904).
* [Various I/O functions support large files on 32-bit Linux](https://github.com/rust-lang/rust/pull/31668).
* [The Unix-specific `raw` modules, which contain a number of
  redefined C types are deprecated](https://github.com/rust-lang/rust/pull/31551), including `os::raw::unix`,
  `os::raw::macos`, and `os::raw::linux`. These modules defined types
  such as `ino_t` and `dev_t`. The inconsistency of these definitions
  across platforms was making it difficult to implement `std`
  correctly. Those that need these definitions should use the `libc`
  crate. [RFC 1415](https://github.com/rust-lang/rfcs/blob/master/text/1415-trim-std-os.md).
* The Unix-specific `MetadataExt` traits, including
  `os::unix::fs::MetadataExt`, which expose values such as inode
  numbers [no longer return platform-specific types](https://github.com/rust-lang/rust/pull/31551), but
  instead return widened integers. [RFC 1415](https://github.com/rust-lang/rfcs/blob/master/text/1415-trim-std-os.md).
* [`btree_set::{IntoIter, Iter, Range}` are covariant](https://github.com/rust-lang/rust/pull/30998).
* [Atomic loads and stores are not volatile](https://github.com/rust-lang/rust/pull/30962).
* [All types in `sync::mpsc` implement `fmt::Debug`](https://github.com/rust-lang/rust/pull/30894).

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
