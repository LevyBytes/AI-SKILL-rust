# `OpenOptions`: `read` and `write`

## `read`

```rust
pub fn read(&mut self, read: bool) -> &mut Self
```

`impl OpenOptions`. Stable since 1.0.0.

Sets the option for read access.

This option, when true, will indicate that the file should be
`read`-able if opened.

### Examples

```rust,no_run
use std::fs::OpenOptions;

let file = OpenOptions::new().read(true).open("foo.txt");
```

## `write`

```rust
pub fn write(&mut self, write: bool) -> &mut Self
```

`impl OpenOptions`. Stable since 1.0.0.

Sets the option for write access.

This option, when true, will indicate that the file should be
`write`-able if opened.

If the file already exists, any write calls on it will overwrite its
contents, without truncating it.

### Examples

```rust,no_run
use std::fs::OpenOptions;

let file = OpenOptions::new().write(true).open("foo.txt");
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L1953).
