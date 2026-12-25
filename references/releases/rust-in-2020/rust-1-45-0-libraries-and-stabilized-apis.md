# Rust 1.45.0 (2020-07-16): Libraries and Stabilized APIs

## Libraries

- [`net::{SocketAddr, SocketAddrV4, SocketAddrV6}` now implements `PartialOrd`
  and `Ord`.](https://github.com/rust-lang/rust/pull/72239/)
- [`proc_macro::TokenStream` now implements `Default`.](https://github.com/rust-lang/rust/pull/72234/)
- [You can now use `char` with
  `ops::{Range, RangeFrom, RangeFull, RangeInclusive, RangeTo}` to iterate over
  a range of codepoints.](https://github.com/rust-lang/rust/pull/72413/) E.g.
  you can now write the following;
  ```rust
  for ch in 'a'..='z' {
      print!("{}", ch);
  }
  println!();
  // Prints "abcdefghijklmnopqrstuvwxyz"
  ```
- [`OsString` now implements `FromStr`.](https://github.com/rust-lang/rust/pull/71662/)
- [The `saturating_neg` method has been added to all signed integer primitive
  types, and the `saturating_abs` method has been added for all integer
  primitive types.](https://github.com/rust-lang/rust/pull/71886/)
- [`Arc<T>`, `Rc<T>` now implement  `From<Cow<'_, T>>`, and `Box` now
  implements `From<Cow>` when `T` is `[T: Copy]`, `str`, `CStr`, `OsStr`,
  or `Path`.](https://github.com/rust-lang/rust/pull/71447/)
- [`Box<[T]>` now implements `From<[T; N]>`.](https://github.com/rust-lang/rust/pull/71095/)
- [`BitOr` and `BitOrAssign` are implemented for all `NonZero`
  integer types.](https://github.com/rust-lang/rust/pull/69813/)
- [The `fetch_min`, and `fetch_max` methods have been added to all atomic
  integer types.](https://github.com/rust-lang/rust/pull/72324/)
- [The `fetch_update` method has been added to all atomic integer types.](https://github.com/rust-lang/rust/pull/71843/)

## Stabilized APIs

- [`Arc::as_ptr`](../../alloc/sync/arc-struct/raw-pointers/into-raw-as-ptr-and-into-raw-with-allocator.md#as_ptr)
- [`BTreeMap::remove_entry`](../../alloc/collections/btree-map/btree-map-struct/remove-and-remove-entry.md#remove_entry)
- [`Rc::as_ptr`](../../alloc/rc/rc-struct/raw-pointers/into-raw-as-ptr-and-into-raw-with-allocator.md#as_ptr)
- [`rc::Weak::as_ptr`](../../alloc/rc/weak-struct/as-ptr.md)
- [`rc::Weak::from_raw`](../../alloc/rc/weak-struct/from-raw-and-from-raw-in.md#from_raw)
- [`rc::Weak::into_raw`](../../alloc/rc/weak-struct/into-raw-and-into-raw-with-allocator.md#into_raw)
- [`str::strip_prefix`](../../core/primitive-types/str-type/trimming/strip-prefix-strip-suffix-and-strip-circumfix.md#strip_prefix)
- [`str::strip_suffix`](../../core/primitive-types/str-type/trimming/strip-prefix-strip-suffix-and-strip-circumfix.md#strip_suffix)
- [`sync::Weak::as_ptr`](../../alloc/sync/weak-struct/as-ptr.md)
- [`sync::Weak::from_raw`](../../alloc/sync/weak-struct/from-raw-and-from-raw-in.md#from_raw)
- [`sync::Weak::into_raw`](../../alloc/sync/weak-struct/into-raw-and-into-raw-with-allocator.md#into_raw)
- [`char::UNICODE_VERSION`](../../core/primitive-types/char-type/unicode-properties/unicode-version.md)
- [`Span::resolved_at`](../../compiler-crates/proc-macro/span-struct/hygiene-call-site-def-site-and-resolved-at.md#resolved_at)
- [`Span::located_at`](../../compiler-crates/proc-macro/span-struct/hygiene-call-site-def-site-and-resolved-at.md#located_at)
- [`Span::mixed_site`](../../compiler-crates/proc-macro/span-struct/hygiene-call-site-def-site-and-resolved-at.md#mixed_site)
- [`unix::process::CommandExt::arg0`](../../std/os/unix/process/command-ext-trait/arg0.md)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
