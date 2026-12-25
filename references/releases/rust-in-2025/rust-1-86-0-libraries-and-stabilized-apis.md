# Rust 1.86.0 (2025-04-03): Libraries and Stabilized APIs

## Libraries

- The type of `FromBytesWithNulError` in `CStr::from_bytes_with_nul(bytes: &[u8]) -> Result<&Self, FromBytesWithNulError>` was [changed from an opaque struct to an enum](https://github.com/rust-lang/rust/pull/134143), allowing users to examine why the conversion failed.
- [Remove `RustcDecodable` and `RustcEncodable`.](https://github.com/rust-lang/rust/pull/134272)
- [Deprecate libtest's `--logfile` option.](https://github.com/rust-lang/rust/pull/134283)
- [On recent versions of Windows, `std::fs::remove_file` will now remove read-only files.](https://github.com/rust-lang/rust/pull/134679)

## Stabilized APIs

- [`{float}::next_down`](../../core/primitive-types/float-types/next-down.md#next_down)
- [`{float}::next_up`](../../core/primitive-types/float-types/next-up.md#next_up)
- [`<[_]>::get_disjoint_mut`](../../core/primitive-types/slice-type/element-access/get-disjoint-mut.md)
- [`<[_]>::get_disjoint_unchecked_mut`](../../core/primitive-types/slice-type/element-access/get-disjoint-unchecked-mut.md)
- [`slice::GetDisjointMutError`](../../core/slice/get-disjoint-mut-error-enum.md)
- [`HashMap::get_disjoint_mut`](../../std/collections/hash-map/hash-map-struct/get-disjoint-mut.md)
- [`HashMap::get_disjoint_unchecked_mut`](../../std/collections/hash-map/hash-map-struct/get-disjoint-unchecked-mut.md)
- [`NonZero::count_ones`](../../core/num/non-zero-struct/integer-methods/count-ones.md)
- [`Vec::pop_if`](../../alloc/vec/vec-struct/removing-elements/pop-and-pop-if.md#pop_if)
- [`sync::Once::wait`](../../std/sync/once-struct/wait-and-wait-force.md#wait)
- [`sync::Once::wait_force`](../../std/sync/once-struct/wait-and-wait-force.md#wait_force)
- [`sync::OnceLock::wait`](../../std/sync/once-lock-struct/wait.md)

These APIs are now stable in const contexts:

- [`hint::black_box`](../../core/hint/black-box-function.md)
- [`io::Cursor::get_mut`](../../core/io/cursor-struct/into-inner-get-ref-and-get-mut.md#get_mut)
- [`io::Cursor::set_position`](../../core/io/cursor-struct/position-and-set-position.md#set_position)
- [`str::is_char_boundary`](../../core/primitive-types/str-type/slicing/is-floor-and-ceil-char-boundary.md#is_char_boundary)
- [`str::split_at`](../../core/primitive-types/str-type/slicing/split-at-and-split-at-mut.md#split_at)
- [`str::split_at_checked`](../../core/primitive-types/str-type/slicing/split-at-checked-and-split-at-mut-checked.md#split_at_checked)
- [`str::split_at_mut`](../../core/primitive-types/str-type/slicing/split-at-and-split-at-mut.md#split_at_mut)
- [`str::split_at_mut_checked`](../../core/primitive-types/str-type/slicing/split-at-checked-and-split-at-mut-checked.md#split_at_mut_checked)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
