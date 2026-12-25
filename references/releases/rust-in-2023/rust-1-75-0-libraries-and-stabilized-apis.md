# Rust 1.75.0 (2023-12-28): Libraries and Stabilized APIs

## Libraries

- [Override `Waker::clone_from` to avoid cloning `Waker`s unnecessarily.](https://github.com/rust-lang/rust/pull/96979/)
- [Implement `BufRead` for `VecDeque<u8>`.](https://github.com/rust-lang/rust/pull/110604/)
- [Implement `FusedIterator` for `DecodeUtf16` when the inner iterator does.](https://github.com/rust-lang/rust/pull/110729/)
- [Implement `Not, Bit{And,Or}{,Assign}` for IP addresses.](https://github.com/rust-lang/rust/pull/113747/)
- [Implement `Default` for `ExitCode`.](https://github.com/rust-lang/rust/pull/114589/)
- [Guarantee representation of None in NPO](https://github.com/rust-lang/rust/pull/115333/)
- [Document when atomic loads are guaranteed read-only.](https://github.com/rust-lang/rust/pull/115577/)
- [Broaden the consequences of recursive TLS initialization.](https://github.com/rust-lang/rust/pull/116172/)
- [Windows: Support sub-millisecond sleep.](https://github.com/rust-lang/rust/pull/116461/)
- [Fix generic bound of `str::SplitInclusive`'s `DoubleEndedIterator` impl](https://github.com/rust-lang/rust/pull/100806/)
- [Fix exit status / wait status on non-Unix `cfg(unix)` platforms.](https://github.com/rust-lang/rust/pull/115108/)

## Stabilized APIs

- [`Atomic*::from_ptr`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicUsize.html#method.from_ptr)
- [`FileTimes`](../../std/fs/file-times-struct.md)
- [`FileTimesExt`](../../std/os/windows/fs/file-times-ext-and-open-options-ext2-traits.md)
- [`File::set_modified`](../../std/fs/file-struct/set-times-and-set-modified.md#set_modified)
- [`File::set_times`](../../std/fs/file-struct/set-times-and-set-modified.md#set_times)
- [`IpAddr::to_canonical`](../../core/net/ip-addr-enum/to-canonical.md)
- [`Ipv6Addr::to_canonical`](../../core/net/ipv6-addr-struct/converting-to-ipv4.md#to_canonical)
- [`Option::as_slice`](../../core/option/option-enum/as-slice-and-as-mut-slice.md#as_slice)
- [`Option::as_mut_slice`](../../core/option/option-enum/as-slice-and-as-mut-slice.md#as_mut_slice)
- [`pointer::byte_add`](../../core/primitive-types/pointer-type/arithmetic/add-and-byte-add-on-const-pointers.md#byte_add)
- [`pointer::byte_offset`](../../core/primitive-types/pointer-type/arithmetic/offset-and-byte-offset-on-const-pointers.md#byte_offset)
- [`pointer::byte_offset_from`](../../core/primitive-types/pointer-type/arithmetic/byte-offset-from.md)
- [`pointer::byte_sub`](../../core/primitive-types/pointer-type/arithmetic/sub-and-byte-sub-on-const-pointers.md#byte_sub)
- [`pointer::wrapping_byte_add`](../../core/primitive-types/pointer-type/arithmetic/wrapping-add-and-wrapping-byte-add-on-const.md#wrapping_byte_add)
- [`pointer::wrapping_byte_offset`](../../core/primitive-types/pointer-type/arithmetic/wrapping-offset-and-wrapping-byte-offset-on-const.md#wrapping_byte_offset)
- [`pointer::wrapping_byte_sub`](../../core/primitive-types/pointer-type/arithmetic/wrapping-sub-and-wrapping-byte-sub-on-const.md#wrapping_byte_sub)

These APIs are now stable in const contexts:

- [`Ipv6Addr::to_ipv4_mapped`](../../core/net/ipv6-addr-struct/converting-to-ipv4.md#to_ipv4_mapped)
- [`MaybeUninit::assume_init_read`](../../core/mem/maybe-uninit-union/assume-init-read.md)
- [`MaybeUninit::zeroed`](../../core/mem/maybe-uninit-union/zeroed.md)
- [`mem::discriminant`](../../core/mem/discriminant-function.md)
- [`mem::zeroed`](../../core/mem/zeroed-function.md)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
