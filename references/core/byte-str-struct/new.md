# `ByteStr`: `new`

```rust
pub const fn new<B: ?Sized + AsRef<[u8]>>(bytes: &B) -> &Self
```

`impl ByteStr`. Nightly-only: `bstr`; const is nightly-only: `const_convert`.

Creates a `ByteStr` slice from anything that can be converted to a byte slice.

This is a zero-cost conversion.

## Example

You can create a `ByteStr` from a byte array, a byte slice or a string slice:

```rust
# #![feature(bstr)]
# use std::bstr::ByteStr;
let a = ByteStr::new(b"abc");
let b = ByteStr::new(&b"abc"[..]);
let c = ByteStr::new("abc");

assert_eq!(a, b);
assert_eq!(a, c);
```

Source: [`bstr`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/bstr/mod.rs#L68).
