# `Read`: `read_to_end`

```rust
fn read_to_end(&mut self, buf: &mut Vec<u8>) -> Result<usize>
```

Provided. Stable since 1.0.0.

Reads all bytes until EOF in this source, placing them into `buf`.

All bytes read from this source will be appended to the specified buffer
`buf`. This function will continuously call [`read()`](read.md) to append more data to
`buf` until [`read()`](read.md) returns either [`Ok(0)`](../../../core/result/result-enum/result-enum.md) or an error of
non-[`ErrorKind::Interrupted`](../../../core/io/error-kind-enum/error-kind-enum.md) kind.

If successful, this function will return the total number of bytes read.

## Errors

If this function encounters an error of the kind
[`ErrorKind::Interrupted`](../../../core/io/error-kind-enum/error-kind-enum.md) then the error is ignored and the operation
will continue.

If any other read error is encountered then this function immediately
returns. Any bytes which have already been read will be appended to
`buf`.

## Examples

`File`s implement `Read`:

```rust,no_run
use std::io;
use std::io::prelude::*;
use std::fs::File;

fn main() -> io::Result<()> {
    let mut f = File::open("foo.txt")?;
    let mut buffer = Vec::new();

    // read the whole file
    f.read_to_end(&mut buffer)?;
    Ok(())
}
```

(See also the `std::fs::read` convenience function for reading from a
file.)

### Implementing `read_to_end`

When implementing the `io::Read` trait, it is recommended to allocate
memory using [`Vec::try_reserve`](../../vec/vec-struct/capacity/try-reserve-and-try-reserve-exact.md#try_reserve). However, this behavior is not guaranteed
by all implementations, and `read_to_end` may not handle out-of-memory
situations gracefully.

```rust,no_run
# #![expect(dead_code)]
# use std::io::{self, BufRead};
# struct Example { example_datasource: io::Empty } impl Example {
# fn get_some_data_for_the_example(&self) -> &'static [u8] { &[] }
fn read_to_end(&mut self, dest_vec: &mut Vec<u8>) -> io::Result<usize> {
    let initial_vec_len = dest_vec.len();
    loop {
        let src_buf = self.example_datasource.fill_buf()?;
        if src_buf.is_empty() {
            break;
        }
        dest_vec.try_reserve(src_buf.len())?;
        dest_vec.extend_from_slice(src_buf);

        // Any irreversible side effects should happen after `try_reserve` succeeds,
        // to avoid losing data on allocation error.
        let read = src_buf.len();
        self.example_datasource.consume(read);
    }
    Ok(dest_vec.len() - initial_vec_len)
}
# }
```

## Usage Notes

`read_to_end` attempts to read a source until EOF, but many sources are continuous streams
that do not send EOF. In these cases, `read_to_end` will block indefinitely. Standard input
is one such stream which may be finite if piped, but is typically continuous. For example,
`cat file | my-rust-program` will correctly terminate with an `EOF` upon closure of cat.
Reading user input or running programs that remain open indefinitely will never terminate
the stream with `EOF` (e.g. `yes | my-rust-program`).

Using `.lines()` with a `BufReader` or using [`read`](read.md) can provide a better solution

Source: [`read.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/read.rs#L290).
