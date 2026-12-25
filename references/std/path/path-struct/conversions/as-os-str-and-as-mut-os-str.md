# `Path`: `as_os_str` and `as_mut_os_str`

## `as_os_str`

```rust
#[must_use]
pub fn as_os_str(&self) -> &OsStr
```

`impl Path`. Stable since 1.0.0.

Yields the underlying [`OsStr`](../../../ffi/os-str/os-str-struct/os-str-struct.md) slice.

### Examples

```rust
use std::path::Path;

let os_str = Path::new("foo.txt").as_os_str();
assert_eq!(os_str, std::ffi::OsStr::new("foo.txt"));
```

## `as_mut_os_str`

```rust
#[must_use]
pub fn as_mut_os_str(&mut self) -> &mut OsStr
```

`impl Path`. Stable since 1.70.0.

Yields a mutable reference to the underlying [`OsStr`](../../../ffi/os-str/os-str-struct/os-str-struct.md) slice.

### Examples

```rust
use std::path::{Path, PathBuf};

let mut path = PathBuf::from("Foo.TXT");

assert_ne!(path, Path::new("foo.txt"));

path.as_mut_os_str().make_ascii_lowercase();
assert_eq!(path, Path::new("foo.txt"));
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L2437).
