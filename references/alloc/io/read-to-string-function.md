# `std::io::read_to_string` function

```rust
pub fn read_to_string<R: Read>(reader: R) -> Result<String>
```

`std::io::read_to_string`, also `alloc::io::read_to_string`. Stable since 1.65.0.

Reads all bytes from a [reader](read-trait/read-trait.md) into a new [`String`](../string/string-struct/string-struct.md).

This is a convenience function for [`Read::read_to_string`](read-trait/read-to-string.md). Using this
function avoids having to create a variable first and provides more type
safety since you can only get the buffer out if there were no errors. (If you
use [`Read::read_to_string`](read-trait/read-to-string.md) you have to remember to check whether the read
succeeded because otherwise your buffer will be empty or only partially full.)

## Performance

The downside of this function's increased ease of use and type safety is
that it gives you less control over performance. For example, you can't
pre-allocate memory like you can using [`String::with_capacity`](../string/string-struct/construction/with-capacity-and-try-with-capacity.md#with_capacity) and
[`Read::read_to_string`](read-trait/read-to-string.md). Also, you can't re-use the buffer if an error
occurs while reading.

In many cases, this function's performance will be adequate and the ease of use
and type safety tradeoffs will be worth it. However, there are cases where you
need more control over performance, and in those cases you should definitely use
[`Read::read_to_string`](read-trait/read-to-string.md) directly.

Note that in some special cases, such as when reading files, this function will
pre-allocate memory based on the size of the input it is reading. In those
cases, the performance should be as good as if you had used
[`Read::read_to_string`](read-trait/read-to-string.md) with a manually pre-allocated buffer.

## Errors

This function forces you to handle errors because the output (the `String`)
is wrapped in a [`Result`](../../core/io/result-alias.md). See [`Read::read_to_string`](read-trait/read-to-string.md) for the errors
that can occur. If any error occurs, you will get an [`Err`](../../core/result/result-enum/result-enum.md), so you
don't have to worry about your buffer being empty or partially full.

## Examples

```rust,no_run
# use std::io;
fn main() -> io::Result<()> {
    let stdin = io::read_to_string(io::stdin())?;
    println!("Stdin was:");
    println!("{stdin}");
    Ok(())
}
```

## Usage Notes

`read_to_string` attempts to read a source until EOF, but many sources are continuous streams
that do not send EOF. In these cases, `read_to_string` will block indefinitely. Standard input
is one such stream which may be finite if piped, but is typically continuous. For example,
`cat file | my-rust-program` will correctly terminate with an `EOF` upon closure of cat.
Reading user input or running programs that remain open indefinitely will never terminate
the stream with `EOF` (e.g. `yes | my-rust-program`).

Using `.lines()` with a `BufReader` or using [`read`](read-trait/read.md) can provide a better solution

Source: [`read.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/read.rs#L777).
