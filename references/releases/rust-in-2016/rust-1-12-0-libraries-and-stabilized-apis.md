# Rust 1.12.0 (2016-09-29): Stabilized APIs and Libraries

## Stabilized APIs

* [`Cell::as_ptr`](../../core/cell/cell-struct/as-ptr.md)
* [`RefCell::as_ptr`](../../core/cell/ref-cell-struct/as-ptr.md)
* [`IpAddr::is_unspecified`](../../core/net/ip-addr-enum/is-unspecified-and-unspecified-from.md#is_unspecified)
* [`IpAddr::is_loopback`](../../core/net/ip-addr-enum/is-loopback.md)
* [`IpAddr::is_multicast`](../../core/net/ip-addr-enum/is-multicast.md)
* [`Ipv4Addr::is_unspecified`](../../core/net/ipv4-addr-struct/unspecified-and-is-unspecified.md#is_unspecified)
* [`Ipv6Addr::octets`](../../core/net/ipv6-addr-struct/octets-from-octets-and-as-octets.md#octets)
* [`LinkedList::contains`](../../alloc/collections/linked-list/linked-list-struct/contains.md)
* [`VecDeque::contains`](../../alloc/collections/vec-deque/vec-deque-struct/searching/contains.md)
* [`ExitStatusExt::from_raw`](../../std/os/unix/process/exit-status-ext-trait/from-raw-and-into-raw.md#from_raw).
  Both on Unix and Windows.
* [`Receiver::recv_timeout`](../../std/sync/mpsc/receiver-struct/recv-timeout.md)
* [`RecvTimeoutError`](../../std/sync/mpsc/recv-timeout-error-enum.md)
* [`BinaryHeap::peek_mut`](../../alloc/collections/binary-heap/binary-heap-struct/peek-and-peek-mut.md#peek_mut)
* [`PeekMut`](../../alloc/collections/binary-heap/peek-mut-struct.md)
* [`iter::Product`](../../core/iter/sum-and-product-traits.md)
* [`iter::Sum`](../../core/iter/sum-and-product-traits.md)
* [`OccupiedEntry::remove_entry`](../../alloc/collections/btree-map/occupied-entry-struct/remove-and-remove-entry.md#remove_entry)
* [`VacantEntry::into_key`](../../alloc/collections/btree-map/vacant-entry-struct/key-and-into-key.md#into_key)

## Libraries

* [The `format!` macro and friends now allow a single argument to be formatted
  in multiple styles](https://github.com/rust-lang/rust/pull/33642)
* [The lifetime bounds on `[T]::binary_search_by` and
  `[T]::binary_search_by_key` have been adjusted to be more flexible](https://github.com/rust-lang/rust/pull/34762)
* [`Option` implements `From` for its contained type](https://github.com/rust-lang/rust/pull/34828)
* [`Cell`, `RefCell` and `UnsafeCell` implement `From` for their contained type](https://github.com/rust-lang/rust/pull/35392)
* [`RwLock` panics if the reader count overflows](https://github.com/rust-lang/rust/pull/35378)
* [`vec_deque::Drain`, `hash_map::Drain` and `hash_set::Drain` are covariant](https://github.com/rust-lang/rust/pull/35354)
* [`vec::Drain` and `binary_heap::Drain` are covariant](https://github.com/rust-lang/rust/pull/34951)
* [`Cow<str>` implements `FromIterator` for `char`, `&str` and `String`](https://github.com/rust-lang/rust/pull/35064)
* [Sockets on Linux are correctly closed in subprocesses via `SOCK_CLOEXEC`](https://github.com/rust-lang/rust/pull/34946)
* [`hash_map::Entry`, `hash_map::VacantEntry` and `hash_map::OccupiedEntry`
  implement `Debug`](https://github.com/rust-lang/rust/pull/34937)
* [`btree_map::Entry`, `btree_map::VacantEntry` and `btree_map::OccupiedEntry`
  implement `Debug`](https://github.com/rust-lang/rust/pull/34885)
* [`String` implements `AddAssign`](https://github.com/rust-lang/rust/pull/34890)
* [Variadic `extern fn` pointers implement the `Clone`, `PartialEq`, `Eq`,
  `PartialOrd`, `Ord`, `Hash`, `fmt::Pointer`, and `fmt::Debug` traits](https://github.com/rust-lang/rust/pull/34879)
* [`FileType` implements `Debug`](https://github.com/rust-lang/rust/pull/34757)
* [References to `Mutex` and `RwLock` are unwind-safe](https://github.com/rust-lang/rust/pull/34756)
* [`mpsc::sync_channel` `Receiver`s return any available message before
  reporting a disconnect](https://github.com/rust-lang/rust/pull/34731)
* [Unicode definitions have been updated to 9.0](https://github.com/rust-lang/rust/pull/34599)
* [`env` iterators implement `DoubleEndedIterator`](https://github.com/rust-lang/rust/pull/33312)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
