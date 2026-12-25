# `clippy::ineffective_open_options` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.76.0.

Message: usage of both `write(true)` and `append(true)` on same `OpenOptions`

## What it does

Checks if both `.write(true)` and `.append(true)` methods are called
on a same `OpenOptions`.

## Why is this bad?

`.append(true)` already enables `write(true)`, making this one
superfluous.

## Example

```rust,no_run
# use std::fs::OpenOptions;
let _ = OpenOptions::new()
           .write(true)
           .append(true)
           .create(true)
           .open("file.json");
```

Use instead:

```rust,no_run
# use std::fs::OpenOptions;
let _ = OpenOptions::new()
           .append(true)
           .create(true)
           .open("file.json");
```

Source: [`ineffective_open_options.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/ineffective_open_options.rs#L10).
