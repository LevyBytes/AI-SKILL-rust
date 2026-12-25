# `std::io::Seek` trait and its methods

- Open when a type should let callers move to any offset, or a function needs a source it can jump around in. [`std::io::Seek` trait](seek-trait.md).
- Open when a file or in-memory stream must jump to an offset, skip ahead or go back to the start. [`Seek`: moving with `seek`, `seek_relative` and `rewind`](seek-seek-relative-and-rewind.md).
- Open when the size of an open file or stream is wanted without losing the present offset. [`Seek`: `stream_len`](stream-len.md).
- Open when code records the present offset, for example to measure how much was read. [`Seek`: `stream_position`](stream-position.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
