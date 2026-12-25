# `CStr`: `to_string_lossy`

```rust
pub fn to_string_lossy(&self) -> Cow<'_, str>
```

`impl CStr`. Stable since 1.4.0.

Converts a `CStr` into a [`Cow<str>`](../cow-enum/cow-enum.md).

If the contents of the `CStr` are valid UTF-8 data, this
function will return a [`Cow::Borrowed(&str)`](../cow-enum/cow-enum.md)
with the corresponding [`&str`](../../core/primitive-types/str-type/str-type.md) slice. Otherwise, it will
replace any invalid UTF-8 sequences with
[`U+FFFD REPLACEMENT CHARACTER`](../../core/primitive-types/char-type/utf8-and-utf16/replacement-character.md) and return a
[`Cow::Owned(String)`](../cow-enum/cow-enum.md) with the result.

## Examples

Calling `to_string_lossy` on a `CStr` containing valid UTF-8. The leading
`c` on the string literal denotes a `CStr`.

```rust
use std::borrow::Cow;

assert_eq!(c"Hello World".to_string_lossy(), Cow::Borrowed("Hello World"));
```

Calling `to_string_lossy` on a `CStr` containing invalid UTF-8:

```rust
use std::borrow::Cow;

assert_eq!(
    c"Hello \xF0\x90\x80World".to_string_lossy(),
    Cow::Owned(String::from("Hello �World")) as Cow<'_, str>
);
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs#L1214).
