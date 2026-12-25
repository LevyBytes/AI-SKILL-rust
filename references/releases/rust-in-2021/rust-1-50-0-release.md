# Rust 1.50.0 (2021-02-11)

## Language

- [You can now use `const` values for `x` in `[x; N]` array expressions.](https://github.com/rust-lang/rust/pull/79270)
  This has been technically possible since 1.38.0, as it was unintentionally stabilized.
- [Assignments to `ManuallyDrop<T>` union fields are now considered safe.](https://github.com/rust-lang/rust/pull/78068)

## Compiler

- [Added tier 3\* support for the `armv5te-unknown-linux-uclibceabi` target.](https://github.com/rust-lang/rust/pull/78142)
- [Added tier 3 support for the `aarch64-apple-ios-macabi` target.](https://github.com/rust-lang/rust/pull/77484)
- [The `x86_64-unknown-freebsd` is now built with the full toolset.](https://github.com/rust-lang/rust/pull/79484)
- [Dropped support for all cloudabi targets.](https://github.com/rust-lang/rust/pull/78439)

\* Refer to Rust's [platform support page](../../compiler/platform-support/target-lists/what-the-tiers-mean.md) for more
information on Rust's tiered platform support.

## Libraries

- [`proc_macro::Punct` now implements `PartialEq<char>`.](https://github.com/rust-lang/rust/pull/78636)
- [`ops::{Index, IndexMut}` are now implemented for fixed sized arrays of any length.](https://github.com/rust-lang/rust/pull/74989)
- [On Unix platforms, the `std::fs::File` type now has a "niche" of `-1`.](https://github.com/rust-lang/rust/pull/74699)
  This value cannot be a valid file descriptor, and now means `Option<File>` takes
  up the same amount of space as `File`.

## Stabilized APIs

- [`bool::then`](../../core/primitive-types/bool-type/then-and-then-some.md#then)
- [`btree_map::Entry::or_insert_with_key`](../../alloc/collections/btree-map/entry-enum/or-insert-or-insert-with-and-or-default.md#or_insert_with_key)
- [`f32::clamp`](../../core/primitive-types/float-types/comparison-and-clamping/clamp.md)
- [`f64::clamp`](../../core/primitive-types/float-types/comparison-and-clamping/clamp.md)
- [`hash_map::Entry::or_insert_with_key`](../../std/collections/hash-map/entry-enum/or-insert-with-and-or-insert-with-key.md#or_insert_with_key)
- [`Ord::clamp`](../../core/cmp/ord-trait/clamp-and-clamp-to.md#clamp)
- [`RefCell::take`](../../core/cell/ref-cell-struct/replace-replace-with-and-take.md#take)
- [`slice::fill`](../../core/primitive-types/slice-type/filling-and-copying/fill-and-fill-with.md#fill)
- [`UnsafeCell::get_mut`](../../core/cell/unsafe-cell-struct/get-mut.md)

The following previously stable methods are now `const`.

- [`IpAddr::is_ipv4`](../../core/net/ip-addr-enum/is-ipv4-and-is-ipv6.md#is_ipv4)
- [`IpAddr::is_ipv6`](../../core/net/ip-addr-enum/is-ipv4-and-is-ipv6.md#is_ipv6)
- [`IpAddr::is_unspecified`](../../core/net/ip-addr-enum/is-unspecified-and-unspecified-from.md#is_unspecified)
- [`IpAddr::is_loopback`](../../core/net/ip-addr-enum/is-loopback.md)
- [`IpAddr::is_multicast`](../../core/net/ip-addr-enum/is-multicast.md)
- [`Ipv4Addr::octets`](../../core/net/ipv4-addr-struct/octets-from-octets-and-as-octets.md#octets)
- [`Ipv4Addr::is_loopback`](../../core/net/ipv4-addr-struct/localhost-and-is-loopback.md#is_loopback)
- [`Ipv4Addr::is_private`](../../core/net/ipv4-addr-struct/is-private.md)
- [`Ipv4Addr::is_link_local`](../../core/net/ipv4-addr-struct/is-link-local.md)
- [`Ipv4Addr::is_multicast`](../../core/net/ipv4-addr-struct/is-multicast.md)
- [`Ipv4Addr::is_broadcast`](../../core/net/ipv4-addr-struct/broadcast-and-is-broadcast.md#is_broadcast)
- [`Ipv4Addr::is_documentation`](../../core/net/ipv4-addr-struct/is-documentation.md)
- [`Ipv4Addr::to_ipv6_compatible`](../../core/net/ipv4-addr-struct/to-ipv6-compatible-and-to-ipv6-mapped.md#to_ipv6_compatible)
- [`Ipv4Addr::to_ipv6_mapped`](../../core/net/ipv4-addr-struct/to-ipv6-compatible-and-to-ipv6-mapped.md#to_ipv6_mapped)
- [`Ipv6Addr::segments`](../../core/net/ipv6-addr-struct/segments-and-from-segments.md#segments)
- [`Ipv6Addr::is_unspecified`](../../core/net/ipv6-addr-struct/unspecified-and-is-unspecified.md#is_unspecified)
- [`Ipv6Addr::is_loopback`](../../core/net/ipv6-addr-struct/localhost-and-is-loopback.md#is_loopback)
- [`Ipv6Addr::is_multicast`](../../core/net/ipv6-addr-struct/is-multicast-and-multicast-scope.md#is_multicast)
- [`Ipv6Addr::to_ipv4`](../../core/net/ipv6-addr-struct/converting-to-ipv4.md#to_ipv4)
- [`Layout::size`](../../core/alloc/layout-struct/size-and-align.md#size)
- [`Layout::align`](../../core/alloc/layout-struct/size-and-align.md#align)
- [`Layout::from_size_align`](../../core/alloc/layout-struct/from-size-align-and-from-size-alignment.md#from_size_align)
- `pow` for all integer types.
- `checked_pow` for all integer types.
- `saturating_pow` for all integer types.
- `wrapping_pow` for all integer types.
- `next_power_of_two` for all unsigned integer types.
- `checked_next_power_of_two` for all unsigned integer types.

## Cargo

- [Added the `[build.rustc-workspace-wrapper]` option.](https://github.com/rust-lang/cargo/pull/8976)
  This option sets a wrapper to execute instead of `rustc`, for workspace members only.
- [`cargo:rerun-if-changed` will now, if provided a directory, scan the entire
  contents of that directory for changes.](https://github.com/rust-lang/cargo/pull/8973)
- [Added the `--workspace` flag to the `cargo update` command.](https://github.com/rust-lang/cargo/pull/8725)

## Misc

- [The search results tab and the help button are focusable with keyboard in rustdoc.](https://github.com/rust-lang/rust/pull/79896)
- [Running tests will now print the total time taken to execute.](https://github.com/rust-lang/rust/pull/75752)

## Compatibility Notes

- [The `compare_and_swap` method on atomics has been deprecated.](https://github.com/rust-lang/rust/pull/79261) It's
  recommended to use the `compare_exchange` and `compare_exchange_weak` methods instead.
- [Changes in how `TokenStream`s are checked have fixed some cases where you could write
  unhygenic `macro_rules!` macros.](https://github.com/rust-lang/rust/pull/79472)
- [`#![test]` as an inner attribute is now considered unstable like other inner macro
  attributes, and reports an error by default through the `soft_unstable` lint.](https://github.com/rust-lang/rust/pull/79003)
- [Overriding a `forbid` lint at the same level that it was set is now a hard error.](https://github.com/rust-lang/rust/pull/78864)
- [You can no longer intercept `panic!` calls by supplying your own macro.](https://github.com/rust-lang/rust/pull/78343) It's
  recommended to use the `#[panic_handler]` attribute to provide your own implementation.
- [Semi-colons after item statements (e.g. `struct Foo {};`) now produce a warning.](https://github.com/rust-lang/rust/pull/78296)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
