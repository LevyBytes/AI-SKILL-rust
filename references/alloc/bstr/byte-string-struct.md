# `std::bstr::ByteString` struct and the `bstr` module

## `std::bstr::ByteString` struct

```rust
#[repr(transparent)]
pub struct ByteString(pub Vec<u8>);
```

`std::bstr::ByteString`, also `alloc::bstr::ByteString`.

Nightly-only: `bstr`.

A wrapper for `Vec<u8>` representing a human-readable string that's conventionally, but not
always, UTF-8.

Unlike `String`, this type permits non-UTF-8 contents, making it suitable for user input,
non-native filenames (as `Path` only supports native filenames), and other applications that
need to round-trip whatever data the user provides.

A `ByteString` owns its contents and can grow and shrink, like a `Vec` or `String`. For a
borrowed byte string, see [`ByteStr`](../../core/byte-str-struct/byte-str-struct.md).

`ByteString` implements `Deref` to `&Vec<u8>`, so all methods available on `&Vec<u8>` are
available on `ByteString`. Similarly, `ByteString` implements `DerefMut` to `&mut Vec<u8>`,
so you can modify a `ByteString` using any method available on `&mut Vec<u8>`.

The `Debug` and `Display` implementations for `ByteString` are the same as those for `ByteStr`,
showing invalid UTF-8 as hex escapes or the Unicode replacement character, respectively.

## `alloc::bstr` module

Module `alloc::bstr`. Nightly-only: `bstr`.

The `ByteStr` and `ByteString` types and trait implementations.

Source: [`bstr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/bstr.rs#L48).
