# `clippy::permissions_set_readonly_false` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.68.0.

Message: Checks for calls to `std::fs::Permissions.set_readonly` with argument `false`

## What it does

Checks for calls to `std::fs::Permissions.set_readonly` with argument `false`.

## Why is this bad?

On Unix platforms this results in the file being world writable,
equivalent to `chmod a+w <file>`.

## Example

```rust,no_run
use std::fs::File;
let f = File::create("foo.txt").unwrap();
let metadata = f.metadata().unwrap();
let mut permissions = metadata.permissions();
permissions.set_readonly(false);
```

Source: [`permissions_set_readonly_false.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/permissions_set_readonly_false.rs#L8).
