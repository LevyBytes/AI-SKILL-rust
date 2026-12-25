# `std::io::Write` trait and its methods

- Open when a type should accept bytes, or a function should take any file, socket or buffer to write to. [`std::io::Write` trait](write-trait.md).
- Open when a sink is implemented, or only a part of the buffer may be accepted in one call. [`Write`: the `write` method and the count it returns](write.md).
- Open when several buffers should go out in one call and the writer may or may not support that efficiently. [`Write`: `write_vectored` and `is_write_vectored`](write-vectored-and-is-write-vectored.md).
- Open when buffered output must reach its destination now. [`Write`: `flush`](flush.md).
- Open when every byte must be written and partial writes should be retried. [`Write`: `write_all`](write-all.md).
- Open when several buffers must be written completely, with retries after partial writes. [`Write`: `write_all_vectored`](write-all-vectored.md).
- Open when `write!` is used with a byte stream and the call it expands to matters. [`std::io::Write`: `write_fmt`](write-fmt.md).
- Open when a writer is passed by value to an adapter or function and needed again afterwards. [`Write`: `by_ref`](by-ref.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
