# `Read`: `read_to_string`

```rust
fn read_to_string(&mut self, buf: &mut String) -> Result<usize>
```

Provided. Stable since 1.0.0.

Reads all bytes until EOF in this source, appending them to `buf`.

If successful, this function returns the number of bytes which were read
and appended to `buf`.

## Errors

If the data in this stream is *not* valid UTF-8 then an error is
returned and `buf` is unchanged.

See [`read_to_end`](read-to-end.md) for other error semantics.

## Examples

`File`s implement `Read`:

```rust,no_run
use std::io;
use std::io::prelude::*;
use std::fs::File;

fn main() -> io::Result<()> {
    let mut f = File::open("foo.txt")?;
    let mut buffer = String::new();

    f.read_to_string(&mut buffer)?;
    Ok(())
}
```

(See also the `std::fs::read_to_string` convenience function for
reading from a file.)

## Usage Notes

`read_to_string` attempts to read a source until EOF, but many sources are continuous streams
that do not send EOF. In these cases, `read_to_string` will block indefinitely. Standard input
is one such stream which may be finite if piped, but is typically continuous. For example,
`cat file | my-rust-program` will correctly terminate with an `EOF` upon closure of cat.
Reading user input or running programs that remain open indefinitely will never terminate
the stream with `EOF` (e.g. `yes | my-rust-program`).

Using `.lines()` with a `BufReader` or using [`read`](read.md) can provide a better solution

Source: [`read.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/read.rs#L342).
