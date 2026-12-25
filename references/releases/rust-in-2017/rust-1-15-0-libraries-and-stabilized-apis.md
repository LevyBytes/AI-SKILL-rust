# Rust 1.15.0 (2017-02-02): Stabilized APIs and Libraries

## Stabilized APIs

* [`std::iter::Iterator::min_by`](../../core/iter/iterator-trait/folding/max-by-min-by-and-by-key.md#min_by)
* [`std::iter::Iterator::max_by`](../../core/iter/iterator-trait/folding/max-by-min-by-and-by-key.md#max_by)
* [`std::os::*::fs::FileExt`](../../std/os/unix/fs/file-ext-trait/file-ext-trait.md)
* [`std::sync::atomic::Atomic*::get_mut`](https://doc.rust-lang.org/std/sync/atomic/struct.AtomicU8.html#method.get_mut)
* [`std::sync::atomic::Atomic*::into_inner`](https://doc.rust-lang.org/std/sync/atomic/struct.AtomicU8.html#method.into_inner)
* [`std::vec::IntoIter::as_slice`](../../alloc/vec/into-iter-struct/as-slice-and-as-mut-slice.md#as_slice)
* [`std::vec::IntoIter::as_mut_slice`](../../alloc/vec/into-iter-struct/as-slice-and-as-mut-slice.md#as_mut_slice)
* [`std::sync::mpsc::Receiver::try_iter`](../../std/sync/mpsc/receiver-struct/iter-and-try-iter.md#try_iter)
* [`std::os::unix::process::CommandExt::before_exec`](../../std/os/unix/process/command-ext-trait/pre-exec-and-before-exec.md#before_exec)
* [`std::rc::Rc::strong_count`](../../alloc/rc/rc-struct/strong-count-and-weak-count.md#strong_count)
* [`std::rc::Rc::weak_count`](../../alloc/rc/rc-struct/strong-count-and-weak-count.md#weak_count)
* [`std::sync::Arc::strong_count`](../../alloc/sync/arc-struct/strong-count-and-weak-count.md#strong_count)
* [`std::sync::Arc::weak_count`](../../alloc/sync/arc-struct/strong-count-and-weak-count.md#weak_count)
* [`std::char::encode_utf8`](../../core/primitive-types/char-type/utf8-and-utf16/encode-utf8-and-encode-utf16.md#encode_utf8)
* [`std::char::encode_utf16`](../../core/primitive-types/char-type/utf8-and-utf16/encode-utf8-and-encode-utf16.md#encode_utf16)
* [`std::cell::Ref::clone`](../../core/cell/ref-struct/clone.md)
* [`std::io::Take::into_inner`](../../core/io/take-struct/wrapped-reader.md#into_inner)

## Libraries

* [The standard sorting algorithm has been rewritten for dramatic performance
  improvements](https://github.com/rust-lang/rust/pull/38192). It is a hybrid merge sort, drawing influences from
  Timsort. Previously it was a naive merge sort.
* [`Iterator::nth` no longer has a `Sized` bound](https://github.com/rust-lang/rust/pull/38134)
* [`Extend<&T>` is specialized for `Vec` where `T: Copy`](https://github.com/rust-lang/rust/pull/38182) to improve
  performance.
* [`chars().count()` is much faster](https://github.com/rust-lang/rust/pull/37888) and so are [`chars().last()`
  and `char_indices().last()`](https://github.com/rust-lang/rust/pull/37882)
* [Fix ARM Objective-C ABI in `std::env::args`](https://github.com/rust-lang/rust/pull/38146)
* [Chinese characters display correctly in `fmt::Debug`](https://github.com/rust-lang/rust/pull/37855)
* [Derive `Default` for `Duration`](https://github.com/rust-lang/rust/pull/37699)
* [Support creation of anonymous pipes on WinXP/2k](https://github.com/rust-lang/rust/pull/37677)
* [`mpsc::RecvTimeoutError` implements `Error`](https://github.com/rust-lang/rust/pull/37527)
* [Don't pass overlapped handles to processes](https://github.com/rust-lang/rust/pull/38835)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
