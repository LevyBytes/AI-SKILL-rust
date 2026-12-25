# `Component`: `as_os_str`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn as_os_str(self) -> &'a OsStr
```

`impl<'a> Component<'a>`. Stable since 1.0.0.

Extracts the underlying [`OsStr`](../ffi/os-str/os-str-struct/os-str-struct.md) slice.

## Examples

```rust
use std::path::Path;

let path = Path::new("./tmp/foo/bar.txt");
let components: Vec<_> = path.components().map(|comp| comp.as_os_str()).collect();
assert_eq!(&components, &[".", "tmp", "foo", "bar.txt"]);
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L574).
