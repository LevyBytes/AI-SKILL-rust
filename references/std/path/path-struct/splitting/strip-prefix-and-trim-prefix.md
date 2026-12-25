# `Path`: `strip_prefix` and `trim_prefix`

## `strip_prefix`

```rust
pub fn strip_prefix<P>(&self, base: P) -> Result<&Path, StripPrefixError>
where
    P: AsRef<Path>,
```

`impl Path`. Stable since 1.7.0.

Returns a path that, when joined onto `base`, yields `self`.

### Errors

If `base` is not a prefix of `self` (i.e., [`starts_with`](../starts-with-and-ends-with.md#starts_with)
returns `false`), returns [`Err`](../../../../core/result/result-enum/result-enum.md).

### Examples

```rust
use std::path::{Path, PathBuf};

let path = Path::new("/test/haha/foo.txt");

assert_eq!(path.strip_prefix("/"), Ok(Path::new("test/haha/foo.txt")));
assert_eq!(path.strip_prefix("/test"), Ok(Path::new("haha/foo.txt")));
assert_eq!(path.strip_prefix("/test/"), Ok(Path::new("haha/foo.txt")));
assert_eq!(path.strip_prefix("/test/haha/foo.txt"), Ok(Path::new("")));
assert_eq!(path.strip_prefix("/test/haha/foo.txt/"), Ok(Path::new("")));

assert!(path.strip_prefix("test").is_err());
assert!(path.strip_prefix("/te").is_err());
assert!(path.strip_prefix("/haha").is_err());

let prefix = PathBuf::from("/test/");
assert_eq!(path.strip_prefix(prefix), Ok(Path::new("haha/foo.txt")));
```

## `trim_prefix`

```rust
#[must_use = "this returns the remaining path as a new path, without modifying the original"]
pub fn trim_prefix<P>(&self, base: P) -> &Path
where
    P: AsRef<Path>,
```

`impl Path`. Stable since 1.100.0.

Returns a path with the optional prefix removed.

If `base` is not a prefix of `self` (i.e., [`starts_with`](../starts-with-and-ends-with.md#starts_with) returns `false`), returns the original path (`self`)

### Examples

```rust
use std::path::Path;

let path = Path::new("/test/haha/foo.txt");

// Prefix present - remove it
assert_eq!(path.trim_prefix("/"), Path::new("test/haha/foo.txt"));
assert_eq!(path.trim_prefix("/test"), Path::new("haha/foo.txt"));
assert_eq!(path.trim_prefix("/test/"), Path::new("haha/foo.txt"));
assert_eq!(path.trim_prefix("/test/haha/foo.txt"), Path::new(""));
assert_eq!(path.trim_prefix("/test/haha/foo.txt/"), Path::new(""));

// Prefix absent - return original
assert_eq!(path.trim_prefix("test"), path);
assert_eq!(path.trim_prefix("/te"), path);
assert_eq!(path.trim_prefix("/haha"), path);
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L2740).
