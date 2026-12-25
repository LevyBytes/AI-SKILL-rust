# `PathBuf`: `add_extension`

```rust
pub fn add_extension<S: AsRef<OsStr>>(&mut self, extension: S) -> bool
```

`impl PathBuf`. Stable since 1.91.0.

Append [`self.extension`](../path-struct/splitting/file-stem-file-prefix-and-extension.md#extension) with `extension`.

Returns `false` and does nothing if [`self.file_name`](../path-struct/splitting/file-name.md) is [`None`](../../../core/option/option-enum/option-enum.md),
returns `true` and updates the extension otherwise.

## Panics

Panics if the passed extension contains a path separator (see
[`is_separator`](../separators-and-is-separator.md#is_separator)).

## Caveats

The appended `extension` may contain dots and will be used in its entirety,
but only the part after the final dot will be reflected in
[`self.extension`](../path-struct/splitting/file-stem-file-prefix-and-extension.md#extension).

See the examples below.

## Examples

```rust
use std::path::{Path, PathBuf};

let mut p = PathBuf::from("/feel/the");

p.add_extension("formatted");
assert_eq!(Path::new("/feel/the.formatted"), p.as_path());

p.add_extension("dark.side");
assert_eq!(Path::new("/feel/the.formatted.dark.side"), p.as_path());

p.set_extension("cookie");
assert_eq!(Path::new("/feel/the.formatted.dark.cookie"), p.as_path());

p.set_extension("");
assert_eq!(Path::new("/feel/the.formatted.dark"), p.as_path());

p.add_extension("");
assert_eq!(Path::new("/feel/the.formatted.dark"), p.as_path());
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L1729).
