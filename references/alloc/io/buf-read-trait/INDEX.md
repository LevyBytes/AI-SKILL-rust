# `std::io::BufRead` trait, with its methods

- Open when reading the declaration and main documentation of `BufRead`, a type of `Read`er which has an internal buffer, allowing it to perform extra ways of reading. [`std::io::BufRead` trait](buf-read-trait.md).
- Open when a parser inspects buffered bytes and marks only the used ones as read. [`BufRead`: working on the internal buffer with `fill_buf` and `consume`](fill-buf-and-consume.md).
- Open when a loop tests for the end of the input before it reads again. [`BufRead`: `has_data_left`](has-data-left.md).
- Open when bytes up to and including a delimiter go into a buffer. [`BufRead`: `read_until`](read-until.md).
- Open when bytes up to and including a delimiter are thrown away. [`BufRead`: `skip_until`](skip-until.md).
- Open when text input is read one line at a time into a `String` that can be reused. [`BufRead`: `read_line`](read-line.md).
- Open when a loop goes over the parts of an input between two delimiter bytes. [`BufRead`: `split`](split.md).
- Open when a loop goes over the lines of an input, each as a new `String` without its line ending. [`BufRead`: `lines`](lines.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
