# `std::io::LineWriter` struct, with its methods

- Open when reading the declaration and main documentation of `LineWriter`, which wraps a writer and buffers output to it, flushing whenever a newline (`0x0a`, `'\n'`) is detected. [`std::io::LineWriter` struct](line-writer-struct.md).
- Open when a writer is wrapped so that output goes out at each newline, with the default or a chosen buffer size. [`LineWriter`: creating one with `new` and `with_capacity`](new-and-with-capacity.md).
- Open when a method of the wrapped writer is called while lines are buffered. [`LineWriter`: reaching the underlying writer with `get_ref` and `get_mut`](get-ref-and-get-mut.md).
- Open when line buffering ends and the wrapped writer is needed back. [`LineWriter`: `into_inner`](into-inner.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
