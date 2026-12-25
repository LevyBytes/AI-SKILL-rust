# `std::process::Stdio` struct and its methods

- Open when asking which types can be turned into a `Stdio`, such as files, pipes and standard streams. [`std::process::Stdio` struct](stdio-struct.md).
- Open when the parent must write a child's input or read its output, without a deadlock on full pipes. [`Stdio`: `piped`](piped.md).
- Open when a child should use the parent's terminal or files directly. [`Stdio`: `inherit`](inherit.md).
- Open when a child's output should be thrown away, or it should read no input. [`Stdio`: `null`](null.md).
- Open when code that receives a `Stdio` must know whether spawning will create a pipe. [`Stdio`: `makes_pipe`](makes-pipe.md).
- Open when one command's output should feed the next, as in a shell pipeline, or a stream should use an open descriptor or handle. [`Stdio`: conversions from `ChildStdin`, `ChildStdout`, `OwnedFd` and `OwnedHandle`](conversions-from-child-pipes-and-descriptors.md).
- Open when a child should read from or write to an open file, or take another child's error stream as input. [`Stdio`: conversions from `File` and `ChildStderr`](conversions-from-files-and-child-stderr.md).
- Open when a child's output should go to the parent's error stream, or its errors to the parent's output. [`Stdio`: conversions from `io::Stdout` and `io::Stderr`](conversions-from-stdout-and-stderr.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
