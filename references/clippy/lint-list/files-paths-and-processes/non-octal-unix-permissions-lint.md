# `clippy::non_octal_unix_permissions` (correctness)

Group: `clippy::correctness`. Default level: deny. Added in: 1.53.0.

Message: use of non-octal value to set unix file permissions, which will be translated into octal

## What it does

Checks for non-octal values used to set Unix file permissions.

## Why is this bad?

They will be converted into octal, creating potentially
unintended file permissions.

## Example

```rust,ignore
use std::fs::OpenOptions;
use std::os::unix::fs::OpenOptionsExt;

let mut options = OpenOptions::new();
options.mode(644);
```

Use instead:

```rust,ignore
use std::fs::OpenOptions;
use std::os::unix::fs::OpenOptionsExt;

let mut options = OpenOptions::new();
options.mode(0o644);
```

Source: [`non_octal_unix_permissions.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/non_octal_unix_permissions.rs#L8).
