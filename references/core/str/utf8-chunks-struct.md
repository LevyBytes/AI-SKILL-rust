# `std::str::Utf8Chunks` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Utf8Chunks<'a> { /* private fields */ }
```

`std::str::Utf8Chunks`, also `core::str::Utf8Chunks`. Stable since 1.79.0.

An iterator used to decode a slice of mostly UTF-8 bytes to string slices
([`&str`](../primitive-types/str-type/str-type.md)) and byte slices ([`&[u8]`](../primitive-types/slice-type/slice-type.md)).

This struct is created by the [`utf8_chunks`](../primitive-types/slice-type/ascii-and-utf8/utf8-chunks.md) method on bytes slices.
If you want a simple conversion from UTF-8 byte slices to string slices,
[`from_utf8`](from-utf8-function.md) is easier to use.

See the [`Utf8Chunk`](utf8-chunk-struct.md) type for documentation of the items yielded by this iterator.

## Examples

This can be used to create functionality similar to
[`String::from_utf8_lossy`](../../alloc/string/string-struct/construction/from-utf8-lossy-and-from-utf8-lossy-owned.md#from_utf8_lossy) without allocating heap memory:

```rust
fn from_utf8_lossy<F>(input: &[u8], mut push: F) where F: FnMut(&str) {
    for chunk in input.utf8_chunks() {
        push(chunk.valid());

        if !chunk.invalid().is_empty() {
            push("\u{FFFD}");
        }
    }
}
```

## Trait implementations

```rust
impl<'a> Clone for Utf8Chunks<'a>
impl<'a> Iterator for Utf8Chunks<'a>
impl FusedIterator for Utf8Chunks<'_>
impl Debug for Utf8Chunks<'_>
```

Source: [`lossy.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/lossy.rs#L185).
