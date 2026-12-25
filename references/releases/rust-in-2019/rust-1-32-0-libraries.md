# Rust 1.32.0 (2019-01-17): Libraries

- [`PathBuf` now implements `FromStr`.](https://github.com/rust-lang/rust/pull/55148/)
- [`Box<[T]>` now implements `FromIterator<T>`.](https://github.com/rust-lang/rust/pull/55843/)
- [The `dbg!` macro has been stabilized.](https://github.com/rust-lang/rust/pull/56395/) This macro enables you to
  easily debug expressions in your rust program. E.g.
  ```rust
  let a = 2;
  let b = dbg!(a * 2) + 1;
  //      ^-- prints: [src/main.rs:4] a * 2 = 4
  assert_eq!(b, 5);
  ```

The following APIs are now `const` functions and can be used in a
`const` context.

- [`Cell::as_ptr`](../../core/cell/cell-struct/as-ptr.md)
- [`UnsafeCell::get`](../../core/cell/unsafe-cell-struct/get-and-raw-get.md#get)
- [`char::is_ascii`](../../core/primitive-types/char-type/ascii/is-ascii-as-ascii-and-as-ascii-unchecked.md#is_ascii)
- [`iter::empty`](../../core/iter/sources/empty-function-and-struct.md)
- [`ManuallyDrop::new`](../../core/mem/manually-drop-struct/new.md)
- [`ManuallyDrop::into_inner`](../../core/mem/manually-drop-struct/into-inner-and-take.md#into_inner)
- [`RangeInclusive::start`](../../core/ops/ranges/range-inclusive-struct/start-end-and-into-inner.md#start)
- [`RangeInclusive::end`](../../core/ops/ranges/range-inclusive-struct/start-end-and-into-inner.md#end)
- [`NonNull::as_ptr`](../../core/ptr/non-null-struct/as-ptr.md)
- [`slice::as_ptr`](../../core/primitive-types/slice-type/views-and-pointers/as-ptr-and-as-mut-ptr.md#as_ptr)
- [`str::as_ptr`](../../core/primitive-types/str-type/utf8-and-bytes/as-ptr-and-as-mut-ptr.md#as_ptr)
- [`Duration::as_secs`](../../core/duration-struct/whole-seconds-millis-micros-and-nanos.md#as_secs)
- [`Duration::subsec_millis`](../../core/duration-struct/subsec-millis-micros-and-nanos.md#subsec_millis)
- [`Duration::subsec_micros`](../../core/duration-struct/subsec-millis-micros-and-nanos.md#subsec_micros)
- [`Duration::subsec_nanos`](../../core/duration-struct/subsec-millis-micros-and-nanos.md#subsec_nanos)
- [`CStr::as_ptr`](../../core/ffi/cstr-struct/as-ptr.md)
- [`Ipv4Addr::is_unspecified`](../../core/net/ipv4-addr-struct/unspecified-and-is-unspecified.md#is_unspecified)
- [`Ipv6Addr::new`](../../core/net/ipv6-addr-struct/new.md)
- [`Ipv6Addr::octets`](../../core/net/ipv6-addr-struct/octets-from-octets-and-as-octets.md#octets)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
