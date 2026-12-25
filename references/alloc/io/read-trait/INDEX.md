# `std::io::Read` trait, with its methods and its trait implementations

- Open when reading the declaration and main documentation of `Read`, the `Read` trait allows for reading bytes from a source. [`std::io::Read` trait](read-trait.md).
- Open when one call should fetch some bytes, possibly fewer than the buffer holds, or `Ok(0)` must be understood. [`Read::read` method](read.md).
- Open when one read should fill a list of buffers in order. [`Read`: filling several buffers with `read_vectored` and `is_read_vectored`](read-vectored-and-is-read-vectored.md).
- Open when all remaining bytes of a reader are needed in a `Vec<u8>`. [`Read`: `read_to_end`](read-to-end.md).
- Open when all remaining text of a reader is appended to a `String`. [`Read`: `read_to_string`](read-to-string.md).
- Open when a buffer must be filled completely or the read should fail. [`Read`: `read_exact`](read-exact.md).
- Open when a buffer should not be zeroed before it is filled through a `BorrowedCursor`. [`Read`: reading into uninitialized memory with `read_buf` and `read_buf_exact`](read-buf-and-read-buf-exact.md).
- Open when an adapter such as `take` should only borrow a reader that is used again afterwards. [`Read`: `by_ref`](by-ref.md).
- Open when a loop goes over the data of a reader one byte at a time. [`Read`: `bytes`](bytes.md).
- Open when two readers should be read one after the other as if they were one. [`Read`: `chain`](chain.md).
- Open when no more than a given number of bytes should be read from a source. [`Read`: `take`](take.md).
- Open when the next bytes of an input are needed as an array of a fixed length. [`Read`: `read_array`](read-array.md).
- Open when a binary format stores integers in little-endian or big-endian order. [`Read`: reading numbers with `read_le` and `read_be`](read-le-and-read-be.md).
- Open when bytes are read from an in-memory slice, or an endless `io::repeat` is read to its end. [`Read` for `&[u8]` and `Repeat`](implementations-for-byte-slices-and-repeat.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
