# Rust 1.4.0 (2015-10-29): Libraries

* [Many APIs were stabilized](https://github.com/rust-lang/rust/pull/28339): `<Box<str>>::into_string`,
  [`Arc::downgrade`](http://doc.rust-lang.org/nightly/alloc/arc/struct.Arc.html#method.downgrade), [`Arc::get_mut`](http://doc.rust-lang.org/nightly/alloc/arc/struct.Arc.html#method.get_mut), [`Arc::make_mut`](http://doc.rust-lang.org/nightly/alloc/arc/struct.Arc.html#method.make_mut),
  [`Arc::try_unwrap`](http://doc.rust-lang.org/nightly/alloc/arc/struct.Arc.html#method.try_unwrap), [`Box::from_raw`](../../alloc/boxed/box-struct/raw-pointers/from-raw.md), [`Box::into_raw`](../../alloc/boxed/box-struct/raw-pointers/into-raw.md), [`CStr::to_str`](../../core/ffi/cstr-struct/to-str.md),
  [`CStr::to_string_lossy`](../../alloc/ffi-c-str/to-string-lossy.md), [`CString::from_raw`](../../alloc/ffi-c-str/cstring-struct/from-raw.md), [`CString::into_raw`](../../alloc/ffi-c-str/cstring-struct/into-raw.md),
  [`IntoRawFd::into_raw_fd`](http://doc.rust-lang.org/nightly/std/os/unix/io/trait.IntoRawFd.html#tymethod.into_raw_fd), [`IntoRawFd`](http://doc.rust-lang.org/nightly/std/os/unix/io/trait.IntoRawFd.html),
  `IntoRawHandle::into_raw_handle`, `IntoRawHandle`,
  `IntoRawSocket::into_raw_socket`, `IntoRawSocket`, [`Rc::downgrade`](../../alloc/rc/rc-struct/downgrade.md),
  [`Rc::get_mut`](../../alloc/rc/rc-struct/inner-value/get-mut.md), [`Rc::make_mut`](../../alloc/rc/rc-struct/inner-value/make-mut.md), [`Rc::try_unwrap`](../../alloc/rc/rc-struct/inner-value/try-unwrap.md), [`Result::expect`](../../core/result/result-enum/expect.md),
  [`String::into_boxed_str`](http://doc.rust-lang.org/nightly/collections/string/struct.String.html#method.into_boxed_str), [`TcpStream::read_timeout`](../../std/net/tcp-stream-struct/read-timeout-and-set-read-timeout.md#read_timeout),
  [`TcpStream::set_read_timeout`](../../std/net/tcp-stream-struct/read-timeout-and-set-read-timeout.md#set_read_timeout), [`TcpStream::set_write_timeout`](../../std/net/tcp-stream-struct/write-timeout-and-set-write-timeout.md#set_write_timeout),
  [`TcpStream::write_timeout`](../../std/net/tcp-stream-struct/write-timeout-and-set-write-timeout.md#write_timeout), [`UdpSocket::read_timeout`](../../std/net/tcp-stream-struct/read-timeout-and-set-read-timeout.md#read_timeout),
  [`UdpSocket::set_read_timeout`](../../std/net/tcp-stream-struct/read-timeout-and-set-read-timeout.md#set_read_timeout), [`UdpSocket::set_write_timeout`](../../std/net/tcp-stream-struct/write-timeout-and-set-write-timeout.md#set_write_timeout),
  [`UdpSocket::write_timeout`](../../std/net/tcp-stream-struct/write-timeout-and-set-write-timeout.md#write_timeout), `Vec::append`, `Vec::split_off`,
  [`VecDeque::append`](../../alloc/collections/vec-deque/vec-deque-struct/adding-elements/append.md), [`VecDeque::retain`](../../alloc/collections/vec-deque/vec-deque-struct/removing-elements/retain-and-retain-mut.md#retain), [`VecDeque::split_off`](../../alloc/collections/vec-deque/vec-deque-struct/removing-elements/split-off.md),
  [`rc::Weak::upgrade`](../../alloc/rc/weak-struct/upgrade.md), [`rc::Weak`](../../alloc/rc/weak-struct/weak-struct.md), [`slice::Iter::as_slice`](../../core/slice/iter-struct/as-slice.md),
  [`slice::IterMut::into_slice`](../../core/slice/iter-mut-struct/into-slice.md), [`str::CharIndices::as_str`](../../core/str/char-indices-struct.md#as_str),
  [`str::Chars::as_str`](../../core/str/chars-struct.md#as_str), [`str::split_at_mut`](../../core/primitive-types/str-type/slicing/split-at-and-split-at-mut.md#split_at_mut), [`str::split_at`](../../core/primitive-types/str-type/slicing/split-at-and-split-at-mut.md#split_at),
  [`sync::Weak::upgrade`](../../alloc/sync/weak-struct/upgrade.md), [`sync::Weak`](../../alloc/sync/weak-struct/weak-struct.md), [`thread::park_timeout`](../../std/thread/park-timeout-and-park-timeout-ms.md),
  [`thread::sleep`](../../std/thread/sleep-and-sleep-ms.md).
* [Some APIs were deprecated](https://github.com/rust-lang/rust/pull/28339): `BTreeMap::with_b`,
  `BTreeSet::with_b`, `Option::as_mut_slice`, `Option::as_slice`,
  `Result::as_mut_slice`, `Result::as_slice`, `f32::from_str_radix`,
  `f64::from_str_radix`.
* [Reverse-searching strings is faster with the 'two-way'
  algorithm](https://github.com/rust-lang/rust/pull/27474).
* [`std::io::copy` allows `?Sized` arguments](https://github.com/rust-lang/rust/pull/27531).
* The `Windows`, `Chunks`, and `ChunksMut` iterators over slices all
  [override `count`, `nth` and `last` with an *O*(1)
  implementation](https://github.com/rust-lang/rust/pull/27652).
* [`Default` is implemented for arrays up to `[T; 32]`](https://github.com/rust-lang/rust/pull/27825).
* [`IntoRawFd` has been added to the Unix-specific prelude,
  `IntoRawSocket` and `IntoRawHandle` to the Windows-specific
  prelude](https://github.com/rust-lang/rust/pull/27896).
* [`Extend<String>` and `FromIterator<String` are both implemented for
  `String`](https://github.com/rust-lang/rust/pull/27956).
* [`IntoIterator` is implemented for references to `Option` and
  `Result`](https://github.com/rust-lang/rust/pull/28039).
* [`HashMap` and `HashSet` implement `Extend<&T>` where `T: Copy`](https://github.com/rust-lang/rust/pull/28094) as part of [RFC 839](https://github.com/rust-lang/rfcs/blob/master/text/0839-embrace-extend-extinguish.md). This will cause type inference
  breakage in rare situations.
* [`BinaryHeap` implements `Debug`](https://github.com/rust-lang/rust/pull/28156).
* [`Borrow` and `BorrowMut` are implemented for fixed-size
  arrays](https://github.com/rust-lang/rust/pull/28197).
* [`extern fn`s with the "Rust" and "C" ABIs implement common
  traits including `Eq`, `Ord`, `Debug`, `Hash`](https://github.com/rust-lang/rust/pull/28268).
* [String comparison is faster](https://github.com/rust-lang/rust/pull/28338).
* `&mut T` where `T: std::fmt::Write` [also implements
  `std::fmt::Write`](https://github.com/rust-lang/rust/pull/28368).
* [A stable regression in `VecDeque::push_back` and other
  capacity-altering methods that caused panics for zero-sized types
  was fixed](https://github.com/rust-lang/rust/pull/28494).
* [Function pointers implement traits for up to 12 parameters](https://github.com/rust-lang/rust/pull/28560).

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
