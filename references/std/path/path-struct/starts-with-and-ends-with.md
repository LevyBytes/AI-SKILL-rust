# `Path`: `starts_with` and `ends_with`

## `starts_with`

```rust
#[must_use]
pub fn starts_with<P: AsRef<Path>>(&self, base: P) -> bool
```

`impl Path`. Stable since 1.0.0.

Determines whether `base` is a prefix of `self`.

Only considers whole path components to match.

### Examples

```rust
use std::path::Path;

let path = Path::new("/etc/passwd");

assert!(path.starts_with("/etc"));
assert!(path.starts_with("/etc/"));
assert!(path.starts_with("/etc/passwd"));
assert!(path.starts_with("/etc/passwd/")); // extra slash is okay
assert!(path.starts_with("/etc/passwd///")); // multiple extra slashes are okay

assert!(!path.starts_with("/e"));
assert!(!path.starts_with("/etc/passwd.txt"));

assert!(!Path::new("/etc/foo.rs").starts_with("/etc/foo"));
```

## `ends_with`

```rust
#[must_use]
pub fn ends_with<P: AsRef<Path>>(&self, child: P) -> bool
```

`impl Path`. Stable since 1.0.0.

Determines whether `child` is a suffix of `self`.

Only considers whole path components to match.

### Examples

```rust
use std::path::Path;

let path = Path::new("/etc/resolv.conf");

assert!(path.ends_with("resolv.conf"));
assert!(path.ends_with("etc/resolv.conf"));
assert!(path.ends_with("/etc/resolv.conf"));

assert!(!path.ends_with("/resolv.conf"));
assert!(!path.ends_with("conf")); // use .extension() instead
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L2811).
