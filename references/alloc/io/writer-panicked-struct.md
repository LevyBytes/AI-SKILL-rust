# `std::io::WriterPanicked` struct

```rust
pub struct WriterPanicked { /* private fields */ }
```

`std::io::WriterPanicked`, also `alloc::io::WriterPanicked`. Stable since 1.56.0.

Error returned for the buffered data from `BufWriter::into_parts`, when the underlying
writer has previously panicked.  Contains the (possibly partly written) buffered data.

## Example

```rust
# // This test requires unwinding to work.
# // Disable it when unwinding isn't available.
# #[cfg(panic = "unwind")]
# fn main() {
use std::io::{self, BufWriter, Write};
use std::panic::{catch_unwind, AssertUnwindSafe};

struct PanickingWriter;
impl Write for PanickingWriter {
  fn write(&mut self, buf: &[u8]) -> io::Result<usize> { panic!() }
  fn flush(&mut self) -> io::Result<()> { panic!() }
}

let mut stream = BufWriter::new(PanickingWriter);
write!(stream, "some data").unwrap();
let result = catch_unwind(AssertUnwindSafe(|| {
    stream.flush().unwrap()
}));
assert!(result.is_err());
let (recovered_writer, buffered_data) = stream.into_parts();
assert!(matches!(recovered_writer, PanickingWriter));
assert_eq!(buffered_data.unwrap_err().into_inner(), b"some data");
# }
# #[cfg(not(panic = "unwind"))]
# fn main() {}
```

## `into_inner`

```rust
#[must_use = "`self` will be dropped if the result is not used"]
pub fn into_inner(self) -> Vec<u8>
```

`impl WriterPanicked`. Stable since 1.56.0.

Returns the perhaps-unwritten data.  Some of this data may have been written by the
panicking call(s) to the underlying writer, so simply writing it again is not a good idea.

## Trait implementations

```rust
impl Error for WriterPanicked
impl Display for WriterPanicked
impl Debug for WriterPanicked
```

Source: [`bufwriter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buffered/bufwriter.rs#L520).
