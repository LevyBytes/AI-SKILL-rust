# Rust 1.89.0 (2025-08-07): Libraries and Stabilized APIs

## Libraries

- [Specify the base path for `file!`](https://github.com/rust-lang/rust/pull/134442)
- [Allow storing `format_args!()` in a variable](https://github.com/rust-lang/rust/pull/140748)
- [Add `#[must_use]` to `[T; N]::map`](https://github.com/rust-lang/rust/pull/140957)
- [Implement `DerefMut` for `Lazy{Cell,Lock}`](https://github.com/rust-lang/rust/pull/129334)
- [Implement `Default` for `array::IntoIter`](https://github.com/rust-lang/rust/pull/141574)
- [Implement `Clone` for `slice::ChunkBy`](https://github.com/rust-lang/rust/pull/138016)
- [Implement `io::Seek` for `io::Take`](https://github.com/rust-lang/rust/pull/138023)

## Stabilized APIs

- [`NonZero<char>`](../../core/num/non-zero-struct/non-zero-struct.md)
- Many intrinsics for x86, not enumerated here
  - [AVX512 intrinsics](https://github.com/rust-lang/rust/issues/111137)
  - [`SHA512`, `SM3` and `SM4` intrinsics](https://github.com/rust-lang/rust/issues/126624)
- [`File::lock`](../../std/fs/file-struct/locking/lock-and-lock-shared.md#lock)
- [`File::lock_shared`](../../std/fs/file-struct/locking/lock-and-lock-shared.md#lock_shared)
- [`File::try_lock`](../../std/fs/file-struct/locking/try-lock.md)
- [`File::try_lock_shared`](../../std/fs/file-struct/locking/try-lock-shared.md)
- [`File::unlock`](../../std/fs/file-struct/locking/unlock.md)
- [`NonNull::from_ref`](../../core/ptr/non-null-struct/from-references.md#from_ref)
- [`NonNull::from_mut`](../../core/ptr/non-null-struct/from-references.md#from_mut)
- [`NonNull::without_provenance`](../../core/ptr/non-null-struct/strict-provenance-addresses.md#without_provenance)
- [`NonNull::with_exposed_provenance`](../../core/ptr/non-null-struct/exposed-provenance.md#with_exposed_provenance)
- [`NonNull::expose_provenance`](../../core/ptr/non-null-struct/exposed-provenance.md#expose_provenance)
- [`OsString::leak`](../../std/ffi/os-str/os-string-struct/leak.md)
- [`PathBuf::leak`](../../std/path/path-buf-struct/leak.md)
- [`Result::flatten`](../../core/result/result-enum/flatten.md)
- [`std::os::linux::net::TcpStreamExt::quickack`](../../std/os/linux/net/tcp-stream-ext-trait.md#quickack)
- [`std::os::linux::net::TcpStreamExt::set_quickack`](../../std/os/linux/net/tcp-stream-ext-trait.md#set_quickack)

These previously stable APIs are now stable in const contexts:

- [`<[T; N]>::as_mut_slice`](../../core/primitive-types/array-type/as-slice-and-as-mut-slice.md#as_mut_slice)
- [`<[u8]>::eq_ignore_ascii_case`](../../core/primitive-types/slice-type/ascii-and-utf8/eq-ignore-ascii-case.md)
- [`str::eq_ignore_ascii_case`](../../core/primitive-types/str-type/ascii-and-case/eq-ignore-ascii-case.md)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
