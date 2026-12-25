# Rust 1.64.0 (2022-09-22): Libraries and Stabilized APIs

## Libraries

- [Remove restrictions on compare-exchange memory ordering.](https://github.com/rust-lang/rust/pull/98383/)
- You can now `write!` or `writeln!` into an `OsString`: [Implement `fmt::Write` for `OsString`](https://github.com/rust-lang/rust/pull/97915/)
- [Make RwLockReadGuard covariant](https://github.com/rust-lang/rust/pull/96820/)
- [Implement `FusedIterator` for `std::net::[Into]Incoming`](https://github.com/rust-lang/rust/pull/97300/)
- [`impl<T: AsRawFd> AsRawFd for {Arc,Box}<T>`](https://github.com/rust-lang/rust/pull/97437/)
- [`ptr::copy` and `ptr::swap` are doing untyped copies](https://github.com/rust-lang/rust/pull/97712/)
- [Add cgroupv1 support to `available_parallelism`](https://github.com/rust-lang/rust/pull/97925/)
- [Mitigate many incorrect uses of `mem::uninitialized`](https://github.com/rust-lang/rust/pull/99182/)

## Stabilized APIs

- [`future::IntoFuture`](../../core/future/into-future-trait.md)
- [`future::poll_fn`](../../core/future/poll-fn.md)
- [`task::ready!`](../../core/task/ready-macro.md)
- [`num::NonZero*::checked_mul`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroUsize.html#method.checked_mul)
- [`num::NonZero*::checked_pow`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroUsize.html#method.checked_pow)
- [`num::NonZero*::saturating_mul`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroUsize.html#method.saturating_mul)
- [`num::NonZero*::saturating_pow`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroUsize.html#method.saturating_pow)
- [`num::NonZeroI*::abs`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroIsize.html#method.abs)
- [`num::NonZeroI*::checked_abs`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroIsize.html#method.checked_abs)
- [`num::NonZeroI*::overflowing_abs`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroIsize.html#method.overflowing_abs)
- [`num::NonZeroI*::saturating_abs`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroIsize.html#method.saturating_abs)
- [`num::NonZeroI*::unsigned_abs`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroIsize.html#method.unsigned_abs)
- [`num::NonZeroI*::wrapping_abs`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroIsize.html#method.wrapping_abs)
- [`num::NonZeroU*::checked_add`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroUsize.html#method.checked_add)
- [`num::NonZeroU*::checked_next_power_of_two`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroUsize.html#method.checked_next_power_of_two)
- [`num::NonZeroU*::saturating_add`](https://doc.rust-lang.org/stable/std/num/struct.NonZeroUsize.html#method.saturating_add)
- [`os::unix::process::CommandExt::process_group`](../../std/os/unix/process/command-ext-trait/process-group-and-setsid.md#process_group)
- [`os::windows::fs::FileTypeExt::is_symlink_dir`](../../std/os/windows/fs/file-type-ext-trait.md#is_symlink_dir)
- [`os::windows::fs::FileTypeExt::is_symlink_file`](../../std/os/windows/fs/file-type-ext-trait.md#is_symlink_file)

These types were previously stable in `std::ffi`, but are now also available in `core` and `alloc`:

- [`core::ffi::CStr`](../../core/ffi/cstr-struct/cstr-struct.md)
- [`core::ffi::FromBytesWithNulError`](https://doc.rust-lang.org/stable/core/ffi/struct.FromBytesWithNulError.html)
- [`alloc::ffi::CString`](../../alloc/ffi-c-str/cstring-struct/cstring-struct.md)
- [`alloc::ffi::FromVecWithNulError`](../../alloc/ffi-c-str/from-vec-with-nul-error-struct.md)
- [`alloc::ffi::IntoStringError`](../../alloc/ffi-c-str/into-string-error-struct.md)
- [`alloc::ffi::NulError`](../../alloc/ffi-c-str/nul-error-struct.md)

These types were previously stable in `std::os::raw`, but are now also available in `core::ffi` and `std::ffi`:

- [`ffi::c_char`](../../core/ffi/c-char-c-schar-and-c-uchar.md)
- [`ffi::c_double`](../../core/ffi/c-float-and-c-double.md)
- [`ffi::c_float`](../../core/ffi/c-float-and-c-double.md)
- [`ffi::c_int`](../../core/ffi/c-short-and-c-int-types.md)
- [`ffi::c_long`](../../core/ffi/c-long-and-c-longlong-types.md)
- [`ffi::c_longlong`](../../core/ffi/c-long-and-c-longlong-types.md)
- [`ffi::c_schar`](../../core/ffi/c-char-c-schar-and-c-uchar.md)
- [`ffi::c_short`](../../core/ffi/c-short-and-c-int-types.md)
- [`ffi::c_uchar`](../../core/ffi/c-char-c-schar-and-c-uchar.md)
- [`ffi::c_uint`](../../core/ffi/c-short-and-c-int-types.md)
- [`ffi::c_ulong`](../../core/ffi/c-long-and-c-longlong-types.md)
- [`ffi::c_ulonglong`](../../core/ffi/c-long-and-c-longlong-types.md)
- [`ffi::c_ushort`](../../core/ffi/c-short-and-c-int-types.md)

These APIs are now usable in const contexts:

- [`slice::from_raw_parts`](../../core/slice/from-raw-parts-and-from-raw-parts-mut-functions.md)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
