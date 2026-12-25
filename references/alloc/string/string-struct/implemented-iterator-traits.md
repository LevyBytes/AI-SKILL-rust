# Traits implemented by `String`: `FromIterator` and `Extend`

```rust
impl FromIterator<String> for Box<str>
impl FromIterator<char> for String
impl<'a> FromIterator<&'a char> for String
impl<'a> FromIterator<&'a str> for String
impl FromIterator<String> for String
impl<A: Allocator> FromIterator<Box<str, A>> for String
impl<'a> FromIterator<Cow<'a, str>> for String
impl FromIterator<AsciiChar> for String
impl<'a> FromIterator<&'a AsciiChar> for String
impl Extend<char> for String
impl<'a> Extend<&'a char> for String
impl<'a> Extend<&'a str> for String
impl<A: Allocator> Extend<Box<str, A>> for String
impl Extend<String> for String
impl<'a> Extend<Cow<'a, str>> for String
impl Extend<AsciiChar> for String
impl<'a> Extend<&'a AsciiChar> for String
impl<'a> FromIterator<String> for Cow<'a, str>
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L353).
