# `std::path::Path` struct

`std::path::Path`.

```rust
#[repr(transparent)]
pub struct Path { /* private fields */ }
```

Stable since 1.0.0.

A slice of a path (akin to [`str`](../../../core/primitive-types/str-type/str-type.md)).

This type supports a number of operations for inspecting a path, including
breaking the path into its components (separated by `/` on Unix and by either
`/` or `\` on Windows), extracting the file name, determining whether the path
is absolute, and so on.

This is an *unsized* type, meaning that it must always be used behind a
pointer like `&` or [`Box`](../../../alloc/boxed/box-struct/box-struct.md). For an owned version of this type,
see [`PathBuf`](../path-buf-struct/path-buf-struct.md).

More details about the overall approach can be found in
the [module documentation](../path-module.md).

## Examples

```rust
use std::path::Path;
use std::ffi::OsStr;

// Note: this example does work on Windows
let path = Path::new("./foo/bar.txt");

let parent = path.parent();
assert_eq!(parent, Some(Path::new("./foo")));

let file_stem = path.file_stem();
assert_eq!(file_stem, Some(OsStr::new("bar")));

let extension = path.extension();
assert_eq!(extension, Some(OsStr::new("txt")));
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L2357).
