# `PathBuf`: `set_extension`

```rust
pub fn set_extension<S: AsRef<OsStr>>(&mut self, extension: S) -> bool
```

`impl PathBuf`. Stable since 1.0.0.

Updates [`self.extension`](../path-struct/splitting/file-stem-file-prefix-and-extension.md#extension) to `Some(extension)` or to `None` if
`extension` is empty.

Returns `false` and does nothing if [`self.file_name`](../path-struct/splitting/file-name.md) is [`None`](../../../core/option/option-enum/option-enum.md),
returns `true` and updates the extension otherwise.

If [`self.extension`](../path-struct/splitting/file-stem-file-prefix-and-extension.md#extension) is [`None`](../../../core/option/option-enum/option-enum.md), the extension is added; otherwise
it is replaced.

If `extension` is the empty string, [`self.extension`](../path-struct/splitting/file-stem-file-prefix-and-extension.md#extension) will be [`None`](../../../core/option/option-enum/option-enum.md)
afterwards, not `Some("")`.

## Panics

Panics if the passed extension contains a path separator (see
[`is_separator`](../separators-and-is-separator.md#is_separator)).

## Caveats

The new `extension` may contain dots and will be used in its entirety,
but only the part after the final dot will be reflected in
[`self.extension`](../path-struct/splitting/file-stem-file-prefix-and-extension.md#extension).

If the file stem contains internal dots and `extension` is empty, part
of the old file stem will be considered the new [`self.extension`](../path-struct/splitting/file-stem-file-prefix-and-extension.md#extension).

See the examples below.

## Examples

```rust
use std::path::{Path, PathBuf};

let mut p = PathBuf::from("/feel/the");

p.set_extension("force");
assert_eq!(Path::new("/feel/the.force"), p.as_path());

p.set_extension("dark.side");
assert_eq!(Path::new("/feel/the.dark.side"), p.as_path());

p.set_extension("cookie");
assert_eq!(Path::new("/feel/the.dark.cookie"), p.as_path());

p.set_extension("");
assert_eq!(Path::new("/feel/the.dark"), p.as_path());

p.set_extension("");
assert_eq!(Path::new("/feel/the"), p.as_path());

p.set_extension("");
assert_eq!(Path::new("/feel/the"), p.as_path());
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L1655).
