# `std::io::Stdin` struct and its methods

- Open when several readers share standard input, or reads do nothing in a Windows process without a console. [`std::io::Stdin` struct](stdin-struct.md).
- Open when many reads from standard input should share one guard, for example inside a loop. [`Stdin`: `lock`](lock.md).
- Open when one typed line should be read, with its newline still at the end. [`Stdin`: `read_line`](read-line.md).
- Open when a filter should process standard input line by line until it ends. [`Stdin`: `lines`](lines.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
