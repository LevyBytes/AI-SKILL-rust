# Rust 1.1.0 (2015-06-25)

* ~850 changes, numerous bugfixes

## Highlights

* The [`std::fs` module has been expanded](https://github.com/rust-lang/rfcs/blob/master/text/1044-io-fs-2.1.md) to expand the set of
  functionality exposed:
  * `DirEntry` now supports optimizations like `file_type` and `metadata` which
    don't incur a syscall on some platforms.
  * A `symlink_metadata` function has been added.
  * The `fs::Metadata` structure now lowers to its OS counterpart, providing
    access to all underlying information.
* The compiler now contains extended explanations of many errors. When an error
  with an explanation occurs the compiler suggests using the `--explain` flag
  to read the explanation. Error explanations are also [available online](https://doc.rust-lang.org/error-index.html).
* Thanks to multiple [improvements](https://github.com/rust-lang/rust/pull/24615) to [type checking](https://github.com/rust-lang/rust/pull/25323), as
  well as other work, the time to bootstrap the compiler decreased by
  32%.

## Libraries

* The [`str::split_whitespace`](../../core/primitive-types/str-type/splitting/split-whitespace.md) method splits a string on unicode
  whitespace boundaries.
* On both Windows and Unix, new extension traits provide conversion of
  I/O types to and from the underlying system handles. On Unix, these
  traits are [`FromRawFd`](https://doc.rust-lang.org/nightly/std/os/unix/io/trait.FromRawFd.html) and [`AsRawFd`](https://doc.rust-lang.org/nightly/std/os/unix/io/trait.AsRawFd.html), on Windows `FromRawHandle`
  and `AsRawHandle`. These are implemented for `File`, `TcpStream`,
  `TcpListener`, and `UpdSocket`. Further implementations for
  `std::process` will be stabilized later.
* On Unix, [`std::os::unix::symlink`](../../std/os/unix/fs/symlink-function.md) creates symlinks. On
  Windows, symlinks can be created with
  `std::os::windows::symlink_dir` and
  `std::os::windows::symlink_file`.
* The `mpsc::Receiver` type can now be converted into an iterator with
  `into_iter` on the [`IntoIterator`](../../core/iter/into-iterator-trait.md) trait.
* `Ipv4Addr` can be created from `u32` with the `From<u32>`
  implementation of the [`From`](../../core/convert/from-trait/from-trait-and-method.md) trait.
* The `Debug` implementation for `RangeFull` [creates output that is
  more consistent with other implementations](https://github.com/rust-lang/rust/pull/24491).
* [`Debug` is implemented for `File`](https://github.com/rust-lang/rust/pull/24598).
* The `Default` implementation for `Arc` [no longer requires `Sync + Send`](https://github.com/rust-lang/rust/pull/24695).
* [The `Iterator` methods `count`, `nth`, and `last` have been
  overridden for slices to have *O*(1) performance instead of *O*(*n*)](https://github.com/rust-lang/rust/pull/24701).
* Incorrect handling of paths on Windows has been improved in both the
  compiler and the standard library.
* [`AtomicPtr` gained a `Default` implementation](https://github.com/rust-lang/rust/pull/24834).
* In accordance with Rust's policy on arithmetic overflow `abs` now
  [panics on overflow when debug assertions are enabled](https://github.com/rust-lang/rust/pull/25441).
* The [`Cloned`](../../core/iter/adapter-types/cloned-struct.md) iterator, which was accidentally left unstable for
  1.0 [has been stabilized](https://github.com/rust-lang/rust/pull/25496).
* The [`Incoming`](../../std/net/incoming-and-into-incoming-structs.md) iterator, which iterates over incoming TCP
  connections, and which was accidentally unnamable in 1.0, [is now
  properly exported](https://github.com/rust-lang/rust/pull/25522).
* [`BinaryHeap`](../../alloc/collections/binary-heap/binary-heap-struct/binary-heap-struct.md) no longer corrupts itself [when functions called by
  `sift_up` or `sift_down` panic](https://github.com/rust-lang/rust/pull/25856).
* The [`split_off`](https://doc.rust-lang.org/nightly/collections/linked_list/struct.LinkedList.html#method.split_off) method of `LinkedList` [no longer corrupts
  the list in certain scenarios](https://github.com/rust-lang/rust/pull/26022).

## Misc

* Type checking performance [has improved notably](https://github.com/rust-lang/rust/pull/24615) with
  [multiple improvements](https://github.com/rust-lang/rust/pull/25323).
* The compiler [suggests code changes](https://github.com/rust-lang/rust/pull/24683) for more errors.
* rustc and it's build system have experimental support for [building
  toolchains against MUSL](https://github.com/rust-lang/rust/pull/24777) instead of glibc on Linux.
* The compiler defines the `target_env` cfg value, which is used for
  distinguishing toolchains that are otherwise for the same
  platform. Presently this is set to `gnu` for common GNU Linux
  targets and for MinGW targets, and `musl` for MUSL Linux targets.
* The [`cargo rustc`](https://github.com/rust-lang/cargo/pull/1568) command invokes a build with custom flags
  to rustc.
* [Android executables are always position independent](https://github.com/rust-lang/rust/pull/24953).
* [The `drop_with_repr_extern` lint warns about mixing `repr(C)`
  with `Drop`](https://github.com/rust-lang/rust/pull/24935).

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
