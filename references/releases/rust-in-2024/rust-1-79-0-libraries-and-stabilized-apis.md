# Rust 1.79.0 (2024-06-13): Libraries and Stabilized APIs

## Libraries

- [Implement `FromIterator` for `(impl Default + Extend, impl Default + Extend)`.](https://github.com/rust-lang/rust/pull/107462/)
- [Implement `{Div,Rem}Assign<NonZero<X>>` on `X`.](https://github.com/rust-lang/rust/pull/121952/)
- [Document overrides of `clone_from()` in core/std.](https://github.com/rust-lang/rust/pull/122201/)
- [Link MSVC default lib in core.](https://github.com/rust-lang/rust/pull/122268/)
- [Caution against using `transmute` between pointers and integers.](https://github.com/rust-lang/rust/pull/122379/)
- [Enable frame pointers for the standard library.](https://github.com/rust-lang/rust/pull/122646/)

## Stabilized APIs

- [`{integer}::unchecked_add`](../../core/primitive-types/integer-types/arithmetic/strict-add-and-unchecked-add.md#unchecked_add)
- [`{integer}::unchecked_mul`](../../core/primitive-types/integer-types/arithmetic/strict-mul-and-unchecked-mul.md#unchecked_mul)
- [`{integer}::unchecked_sub`](../../core/primitive-types/integer-types/arithmetic/unchecked-sub.md#unchecked_sub)
- [`<[T]>::split_at_unchecked`](../../core/primitive-types/slice-type/splitting/split-at-unchecked-and-split-at-mut-unchecked.md#split_at_unchecked)
- [`<[T]>::split_at_mut_unchecked`](../../core/primitive-types/slice-type/splitting/split-at-unchecked-and-split-at-mut-unchecked.md#split_at_mut_unchecked)
- [`<[u8]>::utf8_chunks`](../../core/primitive-types/slice-type/ascii-and-utf8/utf8-chunks.md)
- [`str::Utf8Chunks`](../../core/str/utf8-chunks-struct.md)
- [`str::Utf8Chunk`](../../core/str/utf8-chunk-struct.md)
- [`<*const T>::is_aligned`](../../core/primitive-types/pointer-type/address-and-alignment/is-aligned.md)
- [`<*mut T>::is_aligned`](../../core/primitive-types/pointer-type/address-and-alignment/is-aligned.md)
- [`NonNull::is_aligned`](../../core/ptr/non-null-struct/is-aligned-and-is-aligned-to.md#is_aligned)
- [`<*const [T]>::len`](../../core/primitive-types/pointer-type/raw-slices-and-arrays/len-and-is-empty.md)
- [`<*mut [T]>::len`](../../core/primitive-types/pointer-type/raw-slices-and-arrays/len-and-is-empty.md)
- [`<*const [T]>::is_empty`](../../core/primitive-types/pointer-type/raw-slices-and-arrays/len-and-is-empty.md)
- [`<*mut [T]>::is_empty`](../../core/primitive-types/pointer-type/raw-slices-and-arrays/len-and-is-empty.md)
- [`NonNull::<[T]>::is_empty`](../../core/ptr/non-null-struct/len-and-is-empty.md#is_empty)
- [`CStr::count_bytes`](../../core/ffi/cstr-struct/count-bytes-and-is-empty.md#count_bytes)
- [`io::Error::downcast`](../../alloc/io/error-into-inner-and-downcast.md#downcast)
- [`num::NonZero<T>`](../../core/num/non-zero-struct/non-zero-struct.md)
- [`path::absolute`](../../std/path/absolute-function.md)
- [`proc_macro::Literal::byte_character`](../../compiler-crates/proc-macro/literal-struct/string-character-and-byte-literals.md#byte_character)
- [`proc_macro::Literal::c_string`](../../compiler-crates/proc-macro/literal-struct/string-character-and-byte-literals.md#c_string)

These APIs are now stable in const contexts:

- [`Atomic*::into_inner`](https://doc.rust-lang.org/stable/core/sync/atomic/struct.AtomicUsize.html#method.into_inner)
- [`io::Cursor::new`](../../core/io/cursor-struct/new.md)
- [`io::Cursor::get_ref`](../../core/io/cursor-struct/into-inner-get-ref-and-get-mut.md#get_ref)
- [`io::Cursor::position`](../../core/io/cursor-struct/position-and-set-position.md#position)
- [`io::empty`](../../core/io/empty.md)
- [`io::repeat`](../../core/io/repeat.md)
- [`io::sink`](../../core/io/sink.md)
- [`panic::Location::caller`](../../core/panic/location-struct/caller.md)
- [`panic::Location::file`](../../core/panic/location-struct/file-and-file-as-c-str.md#file)
- [`panic::Location::line`](../../core/panic/location-struct/line-and-column.md#line)
- [`panic::Location::column`](../../core/panic/location-struct/line-and-column.md#column)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
