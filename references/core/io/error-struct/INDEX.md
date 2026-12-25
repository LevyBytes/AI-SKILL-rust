# `std::io::Error` struct and its methods

- Open when naming the error that reading, writing and seeking return. [`std::io::Error` struct](error-struct.md).
- Open when the operating system's number for a failure is needed. [`std::io::Error`: `raw_os_error`](raw-os-error.md).
- Open when a custom payload stored inside an I/O error must be inspected or changed. [`std::io::Error`: `get_ref` and `get_mut`](get-ref-and-get-mut.md).
- Open when code branches on the category of a failure instead of its message. [`std::io::Error`: `kind`](kind.md).
- Open when returning a cheap I/O error that carries only a kind. [`std::io::Error`: `From<ErrorKind>`](from-error-kind.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
