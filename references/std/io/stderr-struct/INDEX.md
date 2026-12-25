# `std::io::Stderr` struct and its methods

- Open when writes to the error stream do nothing in a Windows process without a console, or its traits matter. [`std::io::Stderr` struct](stderr-struct.md).
- Open when several writes to the error stream should share one lock. [`Stderr`: `lock`](lock.md).
- Open when a child's output should go to the parent's error stream. [`Stderr`: conversion into `Stdio`](into-stdio.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
