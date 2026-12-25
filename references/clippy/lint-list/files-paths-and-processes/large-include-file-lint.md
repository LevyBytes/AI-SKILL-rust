# `clippy::large_include_file` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.62.0.

Message: including a large file

## What it does

Checks for the inclusion of large files via `include_bytes!()`
or `include_str!()`.

## Why restrict this?

Including large files can undesirably increase the size of the binary produced by the compiler.
This lint may be used to catch mistakes where an unexpectedly large file is included, or
temporarily to obtain a list of all large files.

## Example

```rust,ignore
let included_str = include_str!("very_large_file.txt");
let included_bytes = include_bytes!("very_large_file.txt");
```

Use instead:

```rust,ignore
use std::fs;

// You can load the file at runtime
let string = fs::read_to_string("very_large_file.txt")?;
let bytes = fs::read("very_large_file.txt")?;
```

## Configuration

- [`max-include-file-size`](../../configuration/lint-configuration/size-and-complexity-limits/passed-value-variant-error-and-include-sizes.md#max-include-file-size): The maximum size of a file included via `include_bytes!()` or `include_str!()`, in bytes (default: `1000000`)

Source: [`large_include_file.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/large_include_file.rs#L10).
