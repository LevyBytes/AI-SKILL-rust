# Rust 1.17.0 (2017-04-27): Stabilized APIs and Libraries

## Stabilized APIs

* [`Arc::into_raw`](../../alloc/sync/arc-struct/raw-pointers/into-raw-as-ptr-and-into-raw-with-allocator.md#into_raw)
* [`Arc::from_raw`](../../alloc/sync/arc-struct/raw-pointers/from-raw.md)
* [`Arc::ptr_eq`](../../alloc/sync/arc-struct/ptr-eq.md)
* [`Rc::into_raw`](../../alloc/rc/rc-struct/raw-pointers/into-raw-as-ptr-and-into-raw-with-allocator.md#into_raw)
* [`Rc::from_raw`](../../alloc/rc/rc-struct/raw-pointers/from-raw.md)
* [`Rc::ptr_eq`](../../alloc/rc/rc-struct/ptr-eq.md)
* [`Ordering::then`](../../core/cmp/ordering-enum/then-and-then-with.md#then)
* [`Ordering::then_with`](../../core/cmp/ordering-enum/then-and-then-with.md#then_with)
* [`BTreeMap::range`](../../alloc/collections/btree-map/btree-map-struct/range-and-range-mut.md#range)
* [`BTreeMap::range_mut`](../../alloc/collections/btree-map/btree-map-struct/range-and-range-mut.md#range_mut)
* [`collections::Bound`](https://doc.rust-lang.org/std/collections/enum.Bound.html)
* [`process::abort`](../../std/process/abort-function.md)
* [`ptr::read_unaligned`](../../core/ptr/read-unaligned-function.md)
* [`ptr::write_unaligned`](../../core/ptr/write-unaligned-function.md)
* [`Result::expect_err`](../../core/result/result-enum/expect-err-and-unwrap-err.md#expect_err)
* [`Cell::swap`](../../core/cell/cell-struct/swap.md)
* [`Cell::replace`](../../core/cell/cell-struct/replace-and-take.md#replace)
* [`Cell::into_inner`](../../core/cell/cell-struct/into-inner.md)
* [`Cell::take`](../../core/cell/cell-struct/replace-and-take.md#take)

## Libraries

* [`BTreeMap` and `BTreeSet` can iterate over ranges](https://github.com/rust-lang/rust/issues/27787)
* [`Cell` can store non-`Copy` types](https://github.com/rust-lang/rust/pull/39793). [RFC 1651](https://github.com/rust-lang/rfcs/blob/master/text/1651-movecell.md)
* [`String` implements `FromIterator<&char>`](https://github.com/rust-lang/rust/pull/40028)
* `Box` [implements](https://github.com/rust-lang/rust/pull/40009) a number of new conversions:
  `From<Box<str>> for String`,
  `From<Box<[T]>> for Vec<T>`,
  `From<Box<CStr>> for CString`,
  `From<Box<OsStr>> for OsString`,
  `From<Box<Path>> for PathBuf`,
  `Into<Box<str>> for String`,
  `Into<Box<[T]>> for Vec<T>`,
  `Into<Box<CStr>> for CString`,
  `Into<Box<OsStr>> for OsString`,
  `Into<Box<Path>> for PathBuf`,
  `Default for Box<str>`,
  `Default for Box<CStr>`,
  `Default for Box<OsStr>`,
  `From<&CStr> for Box<CStr>`,
  `From<&OsStr> for Box<OsStr>`,
  `From<&Path> for Box<Path>`
* [`ffi::FromBytesWithNulError` implements `Error` and `Display`](https://github.com/rust-lang/rust/pull/39960)
* [Specialize `PartialOrd<A> for [A] where A: Ord`](https://github.com/rust-lang/rust/pull/39642)
* [Slightly optimize `slice::sort`](https://github.com/rust-lang/rust/pull/39538)
* [Add `ToString` trait specialization for `Cow<'a, str>` and `String`](https://github.com/rust-lang/rust/pull/39440)
* [`Box<[T]>` implements `From<&[T]> where T: Copy`,
  `Box<str>` implements `From<&str>`](https://github.com/rust-lang/rust/pull/39438)
* [`IpAddr` implements `From` for various arrays. `SocketAddr` implements
  `From<(I, u16)> where I: Into<IpAddr>`](https://github.com/rust-lang/rust/pull/39372)
* [`format!` estimates the needed capacity before writing a string](https://github.com/rust-lang/rust/pull/39356)
* [Support unprivileged symlink creation in Windows](https://github.com/rust-lang/rust/pull/38921)
* [`PathBuf` implements `Default`](https://github.com/rust-lang/rust/pull/38764)
* [Implement `PartialEq<[A]>` for `VecDeque<A>`](https://github.com/rust-lang/rust/pull/38661)
* [`HashMap` resizes adaptively](https://github.com/rust-lang/rust/pull/38368) to guard against DOS attacks
  and poor hash functions.

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
