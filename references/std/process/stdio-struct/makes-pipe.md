# `Stdio`: `makes_pipe`

```rust
pub fn makes_pipe(&self) -> bool
```

`impl Stdio`. Nightly-only: `stdio_makes_pipe`.

Returns `true` if this requires [`Command`](../command-struct/command-struct.md) to create a new pipe.

## Example

```rust
#![feature(stdio_makes_pipe)]
use std::process::Stdio;

let io = Stdio::piped();
assert_eq!(io.makes_pipe(), true);
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/process.rs#L1691).
