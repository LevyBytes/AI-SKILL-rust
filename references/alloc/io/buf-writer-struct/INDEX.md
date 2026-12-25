# `std::io::BufWriter` struct, with its methods and its trait implementations

- Open when reading the declaration and main documentation of `BufWriter`, which wraps a writer and buffers its output. [`std::io::BufWriter` struct](buf-writer-struct.md).
- Open when a writer is wrapped for buffering, with the default or a chosen buffer size. [`BufWriter`: creating one with `new` and `with_capacity`](new-and-with-capacity.md).
- Open when buffering ends, and pending data should be written out or returned. [`BufWriter`: getting the writer back with `into_inner` and `into_parts`](into-inner-and-into-parts.md).
- Open when a method of the wrapped writer is called while output is buffered. [`BufWriter`: reaching the underlying writer with `get_ref` and `get_mut`](get-ref-and-get-mut.md).
- Open when code looks at data not written yet, or at how much fits before a flush. [`BufWriter`: inspecting the internal buffer with `buffer` and `capacity`](buffer-and-capacity.md).
- Open when the write position moves and pending output must be written first. [`BufWriter` implementations of `Seek`](impl-seek.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
