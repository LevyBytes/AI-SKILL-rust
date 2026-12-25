# `std::io::BufReader` struct, with its methods

- Open when reading the declaration and main documentation of `BufReader`, the `BufReader<R>` struct adds buffering to any reader. [`std::io::BufReader` struct](buf-reader-struct.md).
- Open when a reader is wrapped for buffering, with the default or a chosen buffer size. [`BufReader`: creating one with `new` and `with_capacity`](new-and-with-capacity.md).
- Open when the next bytes of an input are examined before they are consumed. [`BufReader`: `peek`](peek.md).
- Open when a method of the wrapped reader is called without giving up the buffer. [`BufReader`: reaching the underlying reader with `get_ref` and `get_mut`](get-ref-and-get-mut.md).
- Open when code looks at bytes already read ahead, or at how many fit. [`BufReader`: inspecting the internal buffer with `buffer` and `capacity`](buffer-and-capacity.md).
- Open when the wrapped reader is needed back, and bytes left in the buffer are lost. [`BufReader`: `into_inner`](into-inner.md).
- Open when the read position moves and the buffered data should survive short jumps. [`BufReader`: seeking with `Seek` and `seek_relative`](seek-and-seek-relative.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
