# Rust 1.10.0 (2016-07-07): Stabilized APIs and Libraries

## Stabilized APIs

* `os::windows::fs::OpenOptionsExt::access_mode`
* `os::windows::fs::OpenOptionsExt::share_mode`
* `os::windows::fs::OpenOptionsExt::custom_flags`
* `os::windows::fs::OpenOptionsExt::attributes`
* `os::windows::fs::OpenOptionsExt::security_qos_flags`
* `os::unix::fs::OpenOptionsExt::custom_flags`
* [`sync::Weak::new`](http://doc.rust-lang.org/alloc/arc/struct.Weak.html#method.new)
* `Default for sync::Weak`
* [`panic::set_hook`](../../std/panic/set-hook-and-take-hook.md)
* [`panic::take_hook`](../../std/panic/set-hook-and-take-hook.md)
* [`panic::PanicInfo`](../../core/panic/panic-info-struct/panic-info-struct.md)
* [`panic::PanicInfo::payload`](../../core/panic/panic-info-struct/message-payload-and-panic-message.md#payload)
* [`panic::PanicInfo::location`](../../core/panic/panic-info-struct/location.md)
* [`panic::Location`](../../core/panic/location-struct/location-struct.md)
* [`panic::Location::file`](../../core/panic/location-struct/file-and-file-as-c-str.md#file)
* [`panic::Location::line`](../../core/panic/location-struct/line-and-column.md#line)
* [`ffi::CStr::from_bytes_with_nul`](../../core/ffi/cstr-struct/from-bytes-with-nul.md#from_bytes_with_nul)
* [`ffi::CStr::from_bytes_with_nul_unchecked`](../../core/ffi/cstr-struct/from-bytes-with-nul.md#from_bytes_with_nul_unchecked)
* [`ffi::FromBytesWithNulError`](http://doc.rust-lang.org/std/ffi/struct.FromBytesWithNulError.html)
* [`fs::Metadata::modified`](../../std/fs/metadata-struct/modified.md)
* [`fs::Metadata::accessed`](../../std/fs/metadata-struct/accessed.md)
* [`fs::Metadata::created`](../../std/fs/metadata-struct/created.md)
* `sync::atomic::Atomic{Usize,Isize,Bool,Ptr}::compare_exchange`
* `sync::atomic::Atomic{Usize,Isize,Bool,Ptr}::compare_exchange_weak`
* `collections::{btree,hash}_map::{Occupied,Vacant,}Entry::key`
* `os::unix::net::{UnixStream, UnixListener, UnixDatagram, SocketAddr}`
* [`SocketAddr::is_unnamed`](../../std/os/unix/net/socket-addr-struct/is-unnamed.md)
* [`SocketAddr::as_pathname`](../../std/os/unix/net/socket-addr-struct/from-pathname-and-as-pathname.md#as_pathname)
* [`UnixStream::connect`](../../std/os/unix/net/unix-stream-struct/connect-and-connect-addr.md#connect)
* [`UnixStream::pair`](../../std/os/unix/net/unix-stream-struct/pair.md)
* [`UnixStream::try_clone`](../../std/os/unix/net/unix-stream-struct/try-clone.md)
* [`UnixStream::local_addr`](../../std/os/unix/net/unix-stream-struct/local-addr-and-peer-addr.md#local_addr)
* [`UnixStream::peer_addr`](../../std/os/unix/net/unix-stream-struct/local-addr-and-peer-addr.md#peer_addr)
* [`UnixStream::set_read_timeout`](../../std/os/unix/net/unix-stream-struct/read-timeout-and-set-read-timeout.md#read_timeout)
* [`UnixStream::set_write_timeout`](../../std/os/unix/net/unix-stream-struct/write-timeout-and-set-write-timeout.md#write_timeout)
* [`UnixStream::read_timeout`](../../std/os/unix/net/unix-stream-struct/read-timeout-and-set-read-timeout.md#read_timeout)
* [`UnixStream::write_timeout`](../../std/os/unix/net/unix-stream-struct/write-timeout-and-set-write-timeout.md#write_timeout)
* [`UnixStream::set_nonblocking`](../../std/os/unix/net/unix-stream-struct/set-nonblocking.md)
* [`UnixStream::take_error`](../../std/os/unix/net/unix-stream-struct/take-error.md)
* [`UnixStream::shutdown`](../../std/os/unix/net/unix-stream-struct/shutdown.md)
* Read/Write/RawFd impls for `UnixStream`
* [`UnixListener::bind`](../../std/os/unix/net/unix-listener-struct/bind-and-bind-addr.md#bind)
* [`UnixListener::accept`](../../std/os/unix/net/unix-listener-struct/accept.md)
* [`UnixListener::try_clone`](../../std/os/unix/net/unix-listener-struct/try-clone.md)
* [`UnixListener::local_addr`](../../std/os/unix/net/unix-listener-struct/local-addr.md)
* [`UnixListener::set_nonblocking`](../../std/os/unix/net/unix-listener-struct/set-nonblocking.md)
* [`UnixListener::take_error`](../../std/os/unix/net/unix-listener-struct/take-error.md)
* [`UnixListener::incoming`](../../std/os/unix/net/unix-listener-struct/incoming.md)
* RawFd impls for `UnixListener`
* [`UnixDatagram::bind`](../../std/os/unix/net/unix-datagram-struct/bind-and-bind-addr.md#bind)
* [`UnixDatagram::unbound`](../../std/os/unix/net/unix-datagram-struct/unbound.md)
* [`UnixDatagram::pair`](../../std/os/unix/net/unix-datagram-struct/pair.md)
* [`UnixDatagram::connect`](../../std/os/unix/net/unix-datagram-struct/connect-and-connect-addr.md#connect)
* [`UnixDatagram::try_clone`](../../std/os/unix/net/unix-datagram-struct/try-clone.md)
* [`UnixDatagram::local_addr`](../../std/os/unix/net/unix-datagram-struct/local-addr-and-peer-addr.md#local_addr)
* [`UnixDatagram::peer_addr`](../../std/os/unix/net/unix-datagram-struct/local-addr-and-peer-addr.md#peer_addr)
* [`UnixDatagram::recv_from`](../../std/os/unix/net/unix-datagram-struct/recv-and-recv-from.md#recv_from)
* [`UnixDatagram::recv`](../../std/os/unix/net/unix-datagram-struct/recv-and-recv-from.md#recv)
* [`UnixDatagram::send_to`](../../std/os/unix/net/unix-datagram-struct/send-send-to-and-send-to-addr.md#send_to)
* [`UnixDatagram::send`](../../std/os/unix/net/unix-datagram-struct/send-send-to-and-send-to-addr.md#send)
* [`UnixDatagram::set_read_timeout`](../../std/os/unix/net/unix-datagram-struct/read-timeout-and-set-read-timeout.md#set_read_timeout)
* [`UnixDatagram::set_write_timeout`](../../std/os/unix/net/unix-datagram-struct/write-timeout-and-set-write-timeout.md#set_write_timeout)
* [`UnixDatagram::read_timeout`](../../std/os/unix/net/unix-datagram-struct/read-timeout-and-set-read-timeout.md#read_timeout)
* [`UnixDatagram::write_timeout`](../../std/os/unix/net/unix-datagram-struct/write-timeout-and-set-write-timeout.md#write_timeout)
* [`UnixDatagram::set_nonblocking`](../../std/os/unix/net/unix-datagram-struct/set-nonblocking.md)
* [`UnixDatagram::take_error`](../../std/os/unix/net/unix-datagram-struct/take-error.md)
* [`UnixDatagram::shutdown`](../../std/os/unix/net/unix-datagram-struct/shutdown.md)
* RawFd impls for `UnixDatagram`
* `{BTree,Hash}Map::values_mut`
* [`<[_]>::binary_search_by_key`](../../core/primitive-types/slice-type/searching/binary-search-by-and-binary-search-by-key.md#binary_search_by_key)

## Libraries

* [The `abs_sub` method of floats is deprecated](https://github.com/rust-lang/rust/pull/33664).
  The semantics of this minor method are subtle and probably not what
  most people want.
* [Add implementation of Ord for Cell\<T> and RefCell\<T> where T: Ord](https://github.com/rust-lang/rust/pull/33306).
* [On Linux, if `HashMap`s can't be initialized with `getrandom` they
  will fall back to `/dev/urandom` temporarily to avoid blocking
  during early boot](https://github.com/rust-lang/rust/pull/33086).
* [Implemented negation for wrapping numerals](https://github.com/rust-lang/rust/pull/33067).
* [Implement `Clone` for `binary_heap::IntoIter`](https://github.com/rust-lang/rust/pull/33050).
* [Implement `Display` and `Hash` for `std::num::Wrapping`](https://github.com/rust-lang/rust/pull/33023).
* [Add `Default` implementation for `&CStr`, `CString`](https://github.com/rust-lang/rust/pull/32990).
* [Implement `From<Vec<T>>` and `Into<Vec<T>>` for `VecDeque<T>`](https://github.com/rust-lang/rust/pull/32866).
* [Implement `Default` for `UnsafeCell`, `fmt::Error`, `Condvar`,
  `Mutex`, `RwLock`](https://github.com/rust-lang/rust/pull/32785).

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
