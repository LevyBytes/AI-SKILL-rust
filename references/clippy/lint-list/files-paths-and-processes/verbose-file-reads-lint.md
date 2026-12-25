# `clippy::verbose_file_reads` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.44.0.

Message: use of `File::read_to_end` or `File::read_to_string`

## What it does

Checks for usage of File::read_to_end and File::read_to_string.

## Why restrict this?

`fs::{read, read_to_string}` provide the same functionality when `buf` is empty with fewer imports and no intermediate values.
See also: [fs::read docs](../../../std/fs/read-and-read-to-string.md), [fs::read_to_string docs](../../../std/fs/read-and-read-to-string.md)

## Example

```rust,no_run
# use std::io::Read;
# use std::fs::File;
let mut f = File::open("foo.txt").unwrap();
let mut bytes = Vec::new();
f.read_to_end(&mut bytes).unwrap();
```

Can be written more concisely as

```rust,no_run
# use std::fs;
let mut bytes = fs::read("foo.txt").unwrap();
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L4876).
