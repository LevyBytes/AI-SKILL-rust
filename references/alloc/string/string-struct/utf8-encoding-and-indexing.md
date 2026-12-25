# `String`: UTF-8 encoding and why `s[0]` does not compile

## UTF-8

`String`s are always valid UTF-8. If you need a non-UTF-8 string, consider
[`OsString`](../../../std/ffi/os-str/os-string-struct/os-string-struct.md). It is similar, but without the UTF-8 constraint. Because UTF-8
is a variable width encoding, `String`s are typically smaller than an array of
the same `char`s:

```rust
// `s` is ASCII which represents each `char` as one byte
let s = "hello";
assert_eq!(s.len(), 5);

// A `char` array with the same contents would be longer because
// every `char` is four bytes
let s = ['h', 'e', 'l', 'l', 'o'];
let size: usize = s.into_iter().map(|c| size_of_val(&c)).sum();
assert_eq!(size, 20);

// However, for non-ASCII strings, the difference will be smaller
// and sometimes they are the same
let s = "💖💖💖💖💖";
assert_eq!(s.len(), 20);

let s = ['💖', '💖', '💖', '💖', '💖'];
let size: usize = s.into_iter().map(|c| size_of_val(&c)).sum();
assert_eq!(size, 20);
```

This raises interesting questions as to how `s[i]` should work.
What should `i` be here? Several options include byte indices and
`char` indices but, because of UTF-8 encoding, only byte indices
would provide constant time indexing. Getting the `i`th `char`, for
example, is available using [`chars`](../../../core/primitive-types/str-type/iterating/chars.md):

```rust
let s = "hello";
let third_character = s.chars().nth(2);
assert_eq!(third_character, Some('l'));

let s = "💖💖💖💖💖";
let third_character = s.chars().nth(2);
assert_eq!(third_character, Some('💖'));
```

Next, what should `s[i]` return? Because indexing returns a reference
to underlying data it could be `&u8`, `&[u8]`, or something similar.
Since we're only providing one index, `&u8` makes the most sense but that
might not be what the user expects and can be explicitly achieved with
[`as_bytes()`](../../../core/primitive-types/str-type/utf8-and-bytes/as-bytes-and-as-bytes-mut.md#as_bytes):

```rust
// The first byte is 104 - the byte value of `'h'`
let s = "hello";
assert_eq!(s.as_bytes()[0], 104);
// or
assert_eq!(s.as_bytes()[0], b'h');

// The first byte is 240 which isn't obviously useful
let s = "💖💖💖💖💖";
assert_eq!(s.as_bytes()[0], 240);
```

Due to these ambiguities/restrictions, indexing with a `usize` is simply
forbidden:

```rust,compile_fail,E0277
let s = "hello";

// The following will not compile!
println!("The first letter of s is {}", s[0]);
```

It is more clear, however, how `&s[i..j]` should work (that is,
indexing with a range). It should accept byte indices (to be constant-time)
and return a `&str` which is UTF-8 encoded. This is also called "string slicing".
Note this will panic if the byte indices provided are not character
boundaries - see [`is_char_boundary`](../../../core/primitive-types/str-type/slicing/is-floor-and-ceil-char-boundary.md) for more details. See the implementations
for [`SliceIndex<str>`](../../../core/slice/slice-index-trait-and-output.md) for more details on string slicing. For a non-panicking
version of string slicing, see [`get`](../../../core/primitive-types/str-type/slicing/get-and-get-mut.md).

The [`bytes`](../../../core/primitive-types/str-type/iterating/bytes.md) and [`chars`](../../../core/primitive-types/str-type/iterating/chars.md) methods return iterators over the bytes and
codepoints of the string, respectively. To iterate over codepoints along
with byte indices, use [`char_indices`](../../../core/primitive-types/str-type/iterating/char-indices.md).

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L353).
