# Traits implemented by `ByteString`: formatting and iterators

## Formatting and error traits

```rust
impl Debug for ByteString
impl Display for ByteString
```

## Iterator traits

```rust
impl FromIterator<char> for ByteString
impl FromIterator<u8> for ByteString
impl<'a> FromIterator<&'a str> for ByteString
impl<'a> FromIterator<&'a [u8]> for ByteString
impl<'a> FromIterator<&'a ByteStr> for ByteString
impl FromIterator<ByteString> for ByteString
```

Source: [`bstr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/bstr.rs#L48).
