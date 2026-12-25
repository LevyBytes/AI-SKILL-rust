# `PathBuf`: `set_trailing_sep`

```rust
pub fn set_trailing_sep(&mut self, trailing_sep: bool)
```

`impl PathBuf`. Nightly-only: `path_trailing_sep`.

Sets whether the path has a trailing [separator](../separators-and-is-separator.md#main_separator).

The value returned by [`has_trailing_sep`](../path-struct/building/trailing-separator.md#has_trailing_sep) will be equivalent to
the provided value if possible.

## Examples

```rust
#![feature(path_trailing_sep)]
use std::path::PathBuf;

let mut p = PathBuf::from("dir");

assert!(!p.has_trailing_sep());
p.set_trailing_sep(false);
assert!(!p.has_trailing_sep());
p.set_trailing_sep(true);
assert!(p.has_trailing_sep());
p.set_trailing_sep(false);
assert!(!p.has_trailing_sep());

p = PathBuf::from("/");
assert!(p.has_trailing_sep());
p.set_trailing_sep(false);
assert!(p.has_trailing_sep());
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L1480).
