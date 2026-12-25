# `Path`: `to_str` and `to_string_lossy`

## `to_str`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub fn to_str(&self) -> Option<&str>
```

`impl Path`. Stable since 1.0.0.

Yields a [`&str`](../../../../core/primitive-types/str-type/str-type.md) slice if the `Path` is valid unicode.

This conversion may entail doing a check for UTF-8 validity.
Note that validation is performed because non-UTF-8 strings are
perfectly valid for some OS.

### Examples

```rust
use std::path::Path;

let path = Path::new("foo.txt");
assert_eq!(path.to_str(), Some("foo.txt"));
```

## `to_string_lossy`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub fn to_string_lossy(&self) -> Cow<'_, str>
```

`impl Path`. Stable since 1.0.0.

Converts a `Path` to a [`Cow<str>`](../../../../alloc/cow-enum/cow-enum.md).

Any non-UTF-8 sequences are replaced with
[`U+FFFD REPLACEMENT CHARACTER`](../../../../core/primitive-types/char-type/utf8-and-utf16/replacement-character.md).

### Examples

Calling `to_string_lossy` on a `Path` with valid unicode:

```rust
use std::path::Path;

let path = Path::new("foo.txt");
assert_eq!(path.to_string_lossy(), "foo.txt");
```

Had `path` contained invalid unicode, the `to_string_lossy` call might
have returned `"fo�.txt"`.

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L2482).
