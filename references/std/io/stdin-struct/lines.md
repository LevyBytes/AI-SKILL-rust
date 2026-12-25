# `Stdin`: `lines`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn lines(self) -> Lines<StdinLock<'static>>
```

`impl Stdin`. Stable since 1.62.0.

Consumes this handle and returns an iterator over input lines.

For detailed semantics of this method, see the documentation on
[`BufRead::lines`](../../../alloc/io/buf-read-trait/lines.md).

## Examples

```rust,no_run
use std::io;

let lines = io::stdin().lines();
for line in lines {
    println!("got a line: {}", line.unwrap());
}
```

Source: [`stdio.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/io/stdio.rs#L454).
