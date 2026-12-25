# `clippy::filetype_is_file` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.42.0.

Message: `FileType::is_file` is not recommended to test for readable file type

## What it does

Checks for `FileType::is_file()`.

## Why restrict this?

When people testing a file type with `FileType::is_file`
they are testing whether a path is something they can get bytes from. But
`is_file` doesn't cover special file types in unix-like systems, and doesn't cover
symlink in windows. Using `!FileType::is_dir()` is a better way to that intention.

## Example

```rust,no_run
# || {
let metadata = std::fs::metadata("foo.txt")?;
let filetype = metadata.file_type();

if filetype.is_file() {
    // read file
}
# Ok::<_, std::io::Error>(())
# };
```

should be written as:

```rust,no_run
# || {
let metadata = std::fs::metadata("foo.txt")?;
let filetype = metadata.file_type();

if !filetype.is_dir() {
    // read file
}
# Ok::<_, std::io::Error>(())
# };
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L734).
