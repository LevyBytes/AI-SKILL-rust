# `Read`: `read_array`

```rust
fn read_array<const N: usize>(&mut self) -> Result<[u8; N]>
where
    Self: Sized,
```

Provided. Nightly-only: `read_array`.

Read and return a fixed array of bytes from this source.

This function uses an array sized based on a const generic size known at compile time. You
can specify the size with turbofish (`reader.read_array::<8>()`), or let type inference
determine the number of bytes needed based on how the return value gets used. For instance,
this function works well with functions like [`u64::from_le_bytes`](../../../core/primitive-types/integer-types/byte-order/from-le-bytes-u64-to-usize.md#from_le_bytes) to turn an array of
bytes into an integer of the same size.

Like `read_exact`, if this function encounters an "end of file" before reading the desired
number of bytes, it returns an error of the kind [`ErrorKind::UnexpectedEof`](../../../core/io/error-kind-enum/error-kind-enum.md).

```rust
#![feature(read_array)]
use std::io::Cursor;
use std::io::prelude::*;

fn main() -> std::io::Result<()> {
    let mut buf = Cursor::new([1, 2, 3, 4, 5, 6, 7, 8, 9, 8, 7, 6, 5, 4, 3, 2]);
    let x = u64::from_le_bytes(buf.read_array()?);
    let y = u32::from_be_bytes(buf.read_array()?);
    let z = u16::from_be_bytes(buf.read_array()?);
    assert_eq!(x, 0x807060504030201);
    assert_eq!(y, 0x9080706);
    assert_eq!(z, 0x504);
    Ok(())
}
```

Source: [`read.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/read.rs#L634).
