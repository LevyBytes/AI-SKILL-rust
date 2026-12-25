# Rust 1.24.0 (2018-02-15)

## Language

- [External `sysv64` ffi is now available.](https://github.com/rust-lang/rust/pull/46528)
  eg. `extern "sysv64" fn foo () {}`

## Compiler

- [rustc now uses 16 codegen units by default for release builds.](https://github.com/rust-lang/rust/pull/46910)
  For the fastest builds, utilize `codegen-units=1`.
- [Added `armv4t-unknown-linux-gnueabi` target.](https://github.com/rust-lang/rust/pull/47018)
- [Add `aarch64-unknown-openbsd` support](https://github.com/rust-lang/rust/pull/46760)

## Libraries

- [`str::find::<char>` now uses memchr.](https://github.com/rust-lang/rust/pull/46735) This should lead to a 10x
  improvement in performance in the majority of cases.
- [`OsStr`'s `Debug` implementation is now lossless and consistent
  with Windows.](https://github.com/rust-lang/rust/pull/46798)
- [`time::{SystemTime, Instant}` now implement `Hash`.](https://github.com/rust-lang/rust/pull/46828)
- [impl `From<bool>` for `AtomicBool`](https://github.com/rust-lang/rust/pull/46293)
- [impl `From<{CString, &CStr}>` for `{Arc<CStr>, Rc<CStr>}`](https://github.com/rust-lang/rust/pull/45990)
- [impl `From<{OsString, &OsStr}>` for `{Arc<OsStr>, Rc<OsStr>}`](https://github.com/rust-lang/rust/pull/45990)
- [impl `From<{PathBuf, &Path}>` for `{Arc<Path>, Rc<Path>}`](https://github.com/rust-lang/rust/pull/45990)
- [float::from_bits now just uses transmute.](https://github.com/rust-lang/rust/pull/46012) This provides
  some optimisations from LLVM.
- [Copied `AsciiExt` methods onto `char`](https://github.com/rust-lang/rust/pull/46077)
- [Remove `T: Sized` requirement on `ptr::is_null()`](https://github.com/rust-lang/rust/pull/46094)
- [impl `From<RecvError>` for `{TryRecvError, RecvTimeoutError}`](https://github.com/rust-lang/rust/pull/45506)
- [Optimised `f32::{min, max}` to generate more efficient x86 assembly](https://github.com/rust-lang/rust/pull/47080)
- [`[u8]::contains` now uses memchr which provides a 3x speed improvement](https://github.com/rust-lang/rust/pull/46713)

## Stabilized APIs

- [`RefCell::replace`](../../core/cell/ref-cell-struct/replace-replace-with-and-take.md#replace)
- [`RefCell::swap`](../../core/cell/ref-cell-struct/swap.md)
- [`atomic::spin_loop_hint`](../../core/sync/atomic/spin-loop-hint-function.md)

The following functions can now be used in a constant expression.
eg. `let buffer: [u8; size_of::<usize>()];`, `static COUNTER: AtomicUsize = AtomicUsize::new(1);`

- [`AtomicBool::new`](https://github.com/rust-lang/rust/pull/46287)
- [`AtomicUsize::new`](https://github.com/rust-lang/rust/pull/46287)
- [`AtomicIsize::new`](https://github.com/rust-lang/rust/pull/46287)
- [`AtomicPtr::new`](https://github.com/rust-lang/rust/pull/46287)
- [`Cell::new`](https://github.com/rust-lang/rust/pull/46287)
- [`{integer}::min_value`](https://github.com/rust-lang/rust/pull/46287)
- [`{integer}::max_value`](https://github.com/rust-lang/rust/pull/46287)
- [`mem::size_of`](https://github.com/rust-lang/rust/pull/46287)
- [`mem::align_of`](https://github.com/rust-lang/rust/pull/46287)
- [`ptr::null`](https://github.com/rust-lang/rust/pull/46287)
- [`ptr::null_mut`](https://github.com/rust-lang/rust/pull/46287)
- [`RefCell::new`](https://github.com/rust-lang/rust/pull/46287)
- [`UnsafeCell::new`](https://github.com/rust-lang/rust/pull/46287)

## Cargo

- [Added a `workspace.default-members` config that
  overrides implied `--all` in virtual workspaces.](https://github.com/rust-lang/cargo/pull/4743)
- [Enable incremental by default on development builds.](https://github.com/rust-lang/cargo/pull/4817) Also added
  configuration keys to `Cargo.toml` and `.cargo/config` to disable on a
  per-project or global basis respectively.

## Compatibility Notes

- [Floating point types `Debug` impl now always prints a decimal point.](https://github.com/rust-lang/rust/pull/46831)
- [`Ipv6Addr` now rejects superfluous `::`'s in IPv6 addresses](https://github.com/rust-lang/rust/pull/46671) This is
  in accordance with IETF RFC 4291 §2.2.
- [Unwinding will no longer go past FFI boundaries, and will instead abort.](https://github.com/rust-lang/rust/pull/46833)
- [`Formatter::flags` method is now deprecated.](https://github.com/rust-lang/rust/pull/46284) The `sign_plus`,
  `sign_minus`, `alternate`, and `sign_aware_zero_pad` should be used instead.
- [Leading zeros in tuple struct members is now an error](https://github.com/rust-lang/rust/pull/47084)
- [`column!()` macro is one-based instead of zero-based](https://github.com/rust-lang/rust/pull/46977)
- [`fmt::Arguments` can no longer be shared across threads](https://github.com/rust-lang/rust/pull/45198)
- [Access to `#[repr(packed)]` struct fields is now unsafe](https://github.com/rust-lang/rust/pull/44884)
- [Cargo sets a different working directory for the compiler](https://github.com/rust-lang/cargo/pull/4788)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
