# `clippy::suspicious_open_options` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.77.0.

Message: suspicious combination of options for opening a file

## What it does

Checks for the suspicious use of `OpenOptions::create()`
without an explicit `OpenOptions::truncate()`.

## Why is this bad?

`create()` alone will either create a new file or open an
existing file. If the file already exists, it will be
overwritten when written to, but the file will not be
truncated by default.
If less data is written to the file
than it already contains, the remainder of the file will
remain unchanged, and the end of the file will contain old
data.
In most cases, one should either use `create_new` to ensure
the file is created from scratch, or ensure `truncate` is
called so that the truncation behaviour is explicit. `truncate(true)`
will ensure the file is entirely overwritten with new data, whereas
`truncate(false)` will explicitly keep the default behavior.

## Example

```rust,no_run
use std::fs::OpenOptions;

OpenOptions::new().create(true);
```

Use instead:

```rust,no_run
use std::fs::OpenOptions;

OpenOptions::new().create(true).truncate(true);
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L3910).
