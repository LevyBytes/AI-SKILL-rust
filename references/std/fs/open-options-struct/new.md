# `OpenOptions`: `new`

```rust
#[must_use]
pub fn new() -> Self
```

`impl OpenOptions`. Stable since 1.0.0.

Creates a blank new set of options ready for configuration.

All options are initially set to `false`.

## Examples

```rust,no_run
use std::fs::OpenOptions;

let mut options = OpenOptions::new();
let file = options.read(true).open("foo.txt");
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L1936).
