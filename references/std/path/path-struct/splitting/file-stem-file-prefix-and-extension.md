# `Path`: `file_stem`, `file_prefix` and `extension`

## `file_stem`

```rust
#[must_use]
pub fn file_stem(&self) -> Option<&OsStr>
```

`impl Path`. Stable since 1.0.0.

Extracts the stem (non-extension) portion of [`self.file_name`](file-name.md).

The stem is:

* [`None`](../../../../core/option/option-enum/option-enum.md), if there is no file name;
* The entire file name if there is no embedded `.`;
* The entire file name if the file name begins with `.` and has no other `.`s within;
* Otherwise, the portion of the file name before the final `.`

### Examples

```rust
use std::path::Path;

assert_eq!("foo", Path::new("foo.rs").file_stem().unwrap());
assert_eq!("foo.tar", Path::new("foo.tar.gz").file_stem().unwrap());
```

### See Also

This method is similar to [`Path::file_prefix`](#file_prefix), which extracts the portion of the file name
before the *first* `.`

## `file_prefix`

```rust
#[must_use]
pub fn file_prefix(&self) -> Option<&OsStr>
```

`impl Path`. Stable since 1.91.0.

Extracts the prefix of [`self.file_name`](file-name.md).

The prefix is:

* [`None`](../../../../core/option/option-enum/option-enum.md), if there is no file name;
* The entire file name if there is no embedded `.`;
* The portion of the file name before the first non-beginning `.`;
* The entire file name if the file name begins with `.` and has no other `.`s within;
* The portion of the file name before the second `.` if the file name begins with `.`

### Examples

```rust
use std::path::Path;

assert_eq!("foo", Path::new("foo.rs").file_prefix().unwrap());
assert_eq!("foo", Path::new("foo.tar.gz").file_prefix().unwrap());
assert_eq!(".config", Path::new(".config").file_prefix().unwrap());
assert_eq!(".config", Path::new(".config.toml").file_prefix().unwrap());
```

### See Also

This method is similar to [`Path::file_stem`](#file_stem), which extracts the portion of the file name
before the *last* `.`

## `extension`

```rust
#[must_use]
pub fn extension(&self) -> Option<&OsStr>
```

`impl Path`. Stable since 1.0.0.

Extracts the extension (without the leading dot) of [`self.file_name`](file-name.md), if possible.

The extension is:

* [`None`](../../../../core/option/option-enum/option-enum.md), if there is no file name;
* [`None`](../../../../core/option/option-enum/option-enum.md), if there is no embedded `.`;
* [`None`](../../../../core/option/option-enum/option-enum.md), if the file name begins with `.` and has no other `.`s within;
* Otherwise, the portion of the file name after the final `.`

### Examples

```rust
use std::path::Path;

assert_eq!("rs", Path::new("foo.rs").extension().unwrap());
assert_eq!("gz", Path::new("foo.tar.gz").extension().unwrap());
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L2900).
