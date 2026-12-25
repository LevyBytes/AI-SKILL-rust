# `Stdin`: `read_line`

```rust
pub fn read_line(&self, buf: &mut String) -> Result<usize>
```

`impl Stdin`. Stable since 1.0.0.

Locks this handle and reads a line of input, appending it to the specified buffer.

For detailed semantics of this method, see the documentation on
[`BufRead::read_line`](../../../alloc/io/buf-read-trait/read-line.md). In particular:

* Previous content of the buffer will be preserved. To avoid appending
  to the buffer, you need to [`clear`](../../../alloc/string/string-struct/removing-text/clear.md) it first.
* The trailing newline character, if any, is included in the buffer.

## Examples

```rust,no_run
use std::io;

let mut input = String::new();
match io::stdin().read_line(&mut input) {
    Ok(n) => {
        println!("{n} bytes read");
        println!("{input}");
    }
    Err(error) => println!("error: {error}"),
}
```

You can run the example one of two ways:

- Pipe some text to it, e.g., `printf foo | path/to/executable`
- Give it text interactively by running the executable directly,
  in which case it will wait for the Enter key to be pressed before
  continuing

Source: [`stdio.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/io/stdio.rs#L433).
