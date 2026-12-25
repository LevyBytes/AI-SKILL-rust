# `PathBuf`: `set_file_name`

```rust
pub fn set_file_name<S: AsRef<OsStr>>(&mut self, file_name: S)
```

`impl PathBuf`. Stable since 1.0.0.

Updates [`self.file_name`](../path-struct/splitting/file-name.md) to `file_name`.

If [`self.file_name`](../path-struct/splitting/file-name.md) was [`None`](../../../core/option/option-enum/option-enum.md), this is equivalent to pushing
`file_name`.

Otherwise it is equivalent to calling [`pop`](pop-and-clear.md#pop) and then pushing
`file_name`. The new path will be a sibling of the original path.
(That is, it will have the same parent.)

The argument is not sanitized, so can include separators. This
behavior may be changed to a panic in the future.

## Examples

```rust
use std::path::PathBuf;

let mut buf = PathBuf::from("/");
assert!(buf.file_name() == None);

buf.set_file_name("foo.txt");
assert!(buf == PathBuf::from("/foo.txt"));
assert!(buf.file_name().is_some());

buf.set_file_name("bar.txt");
assert!(buf == PathBuf::from("/bar.txt"));

buf.set_file_name("baz");
assert!(buf == PathBuf::from("/baz"));

buf.set_file_name("../b/c.txt");
assert!(buf == PathBuf::from("/../b/c.txt"));

buf.set_file_name("baz");
assert!(buf == PathBuf::from("/../b/baz"));
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L1586).
