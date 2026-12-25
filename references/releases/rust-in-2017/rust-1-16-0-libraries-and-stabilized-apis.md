# Rust 1.16.0 (2017-03-16): Stabilized APIs and Libraries

## Stabilized APIs

* [`VecDeque::truncate`](../../alloc/collections/vec-deque/vec-deque-struct/removing-elements/truncate-retain-back-and-truncate-to-range.md#truncate)
* [`VecDeque::resize`](../../alloc/collections/vec-deque/vec-deque-struct/adding-elements/resize-and-resize-with.md#resize)
* [`String::insert_str`](../../alloc/string/string-struct/adding-text/insert-and-insert-str.md#insert_str)
* [`Duration::checked_add`](../../core/duration-struct/checked-add-and-saturating-add.md#checked_add)
* [`Duration::checked_sub`](../../core/duration-struct/checked-sub-and-saturating-sub.md#checked_sub)
* [`Duration::checked_div`](../../core/duration-struct/checked-div.md)
* [`Duration::checked_mul`](../../core/duration-struct/checked-mul-and-saturating-mul.md#checked_mul)
* [`str::replacen`](../../alloc/str/replace-and-replacen.md#replacen)
* [`str::repeat`](../../alloc/str/repeat.md)
* [`SocketAddr::is_ipv4`](../../core/net/socket-addr-enum/is-ipv4-and-is-ipv6.md#is_ipv4)
* [`SocketAddr::is_ipv6`](../../core/net/socket-addr-enum/is-ipv4-and-is-ipv6.md#is_ipv6)
* [`IpAddr::is_ipv4`](../../core/net/ip-addr-enum/is-ipv4-and-is-ipv6.md#is_ipv4)
* [`IpAddr::is_ipv6`](../../core/net/ip-addr-enum/is-ipv4-and-is-ipv6.md#is_ipv6)
* [`Vec::dedup_by`](../../alloc/vec/vec-struct/removing-elements/dedup-by.md)
* [`Vec::dedup_by_key`](../../alloc/vec/vec-struct/removing-elements/dedup-and-dedup-by-key.md#dedup_by_key)
* [`Result::unwrap_or_default`](../../core/result/result-enum/unwrap-with-a-default.md#unwrap_or_default)
* [`<*const T>::wrapping_offset`](../../core/primitive-types/pointer-type/arithmetic/wrapping-offset-and-wrapping-byte-offset-on-const.md#wrapping_offset)
* [`<*mut T>::wrapping_offset`](../../core/primitive-types/pointer-type/arithmetic/wrapping-offset-and-wrapping-byte-offset-on-mut.md)
* `CommandExt::creation_flags`
* [`File::set_permissions`](../../std/fs/file-struct/set-permissions.md)
* [`String::split_off`](../../alloc/string/string-struct/removing-text/split-off.md)

## Libraries

* [`[T]::binary_search` and `[T]::binary_search_by_key` now take
  their argument by `Borrow` parameter](https://github.com/rust-lang/rust/pull/37761)
* [All public types in std implement `Debug`](https://github.com/rust-lang/rust/pull/38006)
* [`IpAddr` implements `From<Ipv4Addr>` and `From<Ipv6Addr>`](https://github.com/rust-lang/rust/pull/38327)
* [`Ipv6Addr` implements `From<[u16; 8]>`](https://github.com/rust-lang/rust/pull/38131)
* [Ctrl-Z returns from `Stdin.read()` when reading from the console on
  Windows](https://github.com/rust-lang/rust/pull/38274)
* [std: Fix partial writes in `LineWriter`](https://github.com/rust-lang/rust/pull/38062)
* [std: Clamp max read/write sizes on Unix](https://github.com/rust-lang/rust/pull/38622)
* [Use more specific panic message for `&str` slicing errors](https://github.com/rust-lang/rust/pull/38066)
* [`TcpListener::set_only_v6` is deprecated](https://github.com/rust-lang/rust/pull/38304). This
  functionality cannot be achieved in std currently.
* [`writeln!`, like `println!`, now accepts a form with no string
  or formatting arguments, to just print a newline](https://github.com/rust-lang/rust/pull/38469)
* [Implement `iter::Sum` and `iter::Product` for `Result`](https://github.com/rust-lang/rust/pull/38580)
* [Reduce the size of static data in `std_unicode::tables`](https://github.com/rust-lang/rust/pull/38781)
* [`char::EscapeDebug`, `EscapeDefault`, `EscapeUnicode`,
  `CaseMappingIter`, `ToLowercase`, `ToUppercase`, implement
  `Display`](https://github.com/rust-lang/rust/pull/38909)
* [`Duration` implements `Sum`](https://github.com/rust-lang/rust/pull/38712)
* [`String` implements `ToSocketAddrs`](https://github.com/rust-lang/rust/pull/39048)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
