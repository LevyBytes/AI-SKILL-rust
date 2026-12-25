# Rust 1.56.0 (2021-10-21): Libraries and Stabilised APIs

## Libraries

- [Allow writing of incomplete UTF-8 sequences via stdout/stderr on Windows.](https://github.com/rust-lang/rust/pull/83342)
  The Windows console still requires valid Unicode, but this change allows
  splitting a UTF-8 character across multiple write calls. This allows, for
  instance, programs that just read and write data buffers (e.g. copying a file
  to stdout) without regard for Unicode or character boundaries.
- [Prefer `AtomicU{64,128}` over Mutex for Instant backsliding protection.](https://github.com/rust-lang/rust/pull/83093)
  For this use case, atomics scale much better under contention.
- [Implement `Extend<(A, B)>` for `(Extend<A>, Extend<B>)`](https://github.com/rust-lang/rust/pull/85835)
- [impl Default, Copy, Clone for std::io::Sink and std::io::Empty](https://github.com/rust-lang/rust/pull/86744)
- [`impl From<[(K, V); N]>` for all collections.](https://github.com/rust-lang/rust/pull/84111)
- [Remove `P: Unpin` bound on impl Future for Pin.](https://github.com/rust-lang/rust/pull/81363)
- [Treat invalid environment variable names as nonexistent.](https://github.com/rust-lang/rust/pull/86183)
  Previously, the environment functions would panic if given a variable name
  with an internal null character or equal sign (`=`). Now, these functions will
  just treat such names as nonexistent variables, since the OS cannot represent
  the existence of a variable with such a name.

## Stabilised APIs

- [`std::os::unix::fs::chroot`](../../std/os/unix/fs/chroot-function.md)
- [`UnsafeCell::raw_get`](../../core/cell/unsafe-cell-struct/get-and-raw-get.md#raw_get)
- [`BufWriter::into_parts`](../../alloc/io/buf-writer-struct/into-inner-and-into-parts.md#into_parts)
- [`core::panic::{UnwindSafe, RefUnwindSafe, AssertUnwindSafe}`](https://github.com/rust-lang/rust/pull/84662)
  These APIs were previously stable in `std`, but are now also available in `core`.
- [`Vec::shrink_to`](../../alloc/vec/vec-struct/capacity/shrink-to-fit-and-shrink-to.md#shrink_to)
- [`String::shrink_to`](../../alloc/string/string-struct/capacity/shrink-to-fit-and-shrink-to.md#shrink_to)
- [`OsString::shrink_to`](../../std/ffi/os-str/os-string-struct/shrink-to-fit-and-shrink-to.md#shrink_to)
- [`PathBuf::shrink_to`](../../std/path/path-buf-struct/capacity-reserve-and-shrink.md#shrink_to)
- [`BinaryHeap::shrink_to`](../../alloc/collections/binary-heap/binary-heap-struct/shrink-to-fit-and-shrink-to.md#shrink_to)
- [`VecDeque::shrink_to`](../../alloc/collections/vec-deque/vec-deque-struct/capacity/shrink-to-fit-and-shrink-to.md#shrink_to)
- [`HashMap::shrink_to`](../../std/collections/hash-map/hash-map-struct/shrink-to-fit-and-shrink-to.md#shrink_to)
- [`HashSet::shrink_to`](../../std/collections/hash-set/hash-set-struct/shrink-to-fit-and-shrink-to.md#shrink_to)

These APIs are now usable in const contexts:

- [`std::mem::transmute`](../../core/intrinsics/transmute/transmute-function.md)
- [`[T]::first`](../../core/primitive-types/slice-type/element-access/first-first-mut-last-and-last-mut.md#first)
- [`[T]::split_first`](../../core/primitive-types/slice-type/splitting/split-first-and-split-last.md#split_first)
- [`[T]::last`](../../core/primitive-types/slice-type/element-access/first-first-mut-last-and-last-mut.md#last)
- [`[T]::split_last`](../../core/primitive-types/slice-type/splitting/split-first-and-split-last.md#split_last)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
