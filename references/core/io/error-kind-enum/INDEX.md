# `std::io::ErrorKind` enum and its variants

- Open when code or a test reacts to several failure categories and later versions may add variants. [`std::io::ErrorKind` enum and how to match on it](error-kind-enum.md).
- Open when a `match` on a failed file or socket operation needs the meaning of a kind such as `ConnectionReset` or `AlreadyExists`. [`ErrorKind` variants from `NotFound` to `WriteZero`: files, permissions, network, directories, invalid input and timeouts](not-found-network-and-filesystem-kinds.md).
- Open when a full disk, exceeded quota, interrupted system call, `UnexpectedEof` or uncategorized failure must be told apart. [`ErrorKind` variants from `StorageFull` to `Other`: storage, busy resources, interruption, memory and unsupported operations](storage-interruption-and-platform-kinds.md).
- Open when a bare kind should become an I/O error without a heap allocation. [`From<ErrorKind>` for `std::io::Error`, seen from `ErrorKind`](from-error-kind-for-error.md).
- Open when a kind should be printed without building a full `std::io::Error` first. [`ErrorKind` implementations of `Display`](impl-display.md).
- Open when a bound or conversion depends on which traits `ErrorKind` implements. [Traits implemented by `ErrorKind`](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
