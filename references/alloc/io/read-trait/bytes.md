# `Read`: `bytes`

```rust
fn bytes(self) -> Bytes<Self>
where
    Self: Sized,
```

Provided. Stable since 1.0.0.

Transforms this `Read` instance to an [`Iterator`](../../../core/iter/iterator-trait/iterator-trait-and-item.md) over its bytes.

The returned type implements [`Iterator`](../../../core/iter/iterator-trait/iterator-trait-and-item.md) where the [`Item`](../../../core/iter/iterator-trait/iterator-trait-and-item.md) is
[`Result<u8, io::Error>`](../../../core/result/result-enum/result-enum.md).
The yielded item is [`Ok`](../../../core/result/result-enum/result-enum.md) if a byte was successfully read and [`Err`](../../../core/result/result-enum/result-enum.md)
otherwise. EOF is mapped to returning [`None`](../../../core/option/option-enum/option-enum.md) from this iterator.

The default implementation calls `read` for each byte,
which can be very inefficient for data that's not in memory,
such as `File`. Consider using a `BufReader` in such cases.

## Errors

When the returned iterator calls [`Iterator::next`](../../../core/iter/iterator-trait/advancing/next.md),
if it encounters an error of the kind [`ErrorKind::Interrupted`](../../../core/io/error-kind-enum/error-kind-enum.md)
then the error is ignored and it will try to read the byte again.

## Examples

`File`s implement `Read`:

```rust,no_run
use std::io;
use std::io::prelude::*;
use std::io::BufReader;
use std::fs::File;

fn main() -> io::Result<()> {
    let f = BufReader::new(File::open("foo.txt")?);

    for byte in f.bytes() {
        println!("{}", byte?);
    }
    Ok(())
}
```

Source: [`read.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/read.rs#L523).
