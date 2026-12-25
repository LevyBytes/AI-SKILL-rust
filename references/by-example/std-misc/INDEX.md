# Std misc: threads, files, processes and arguments

- Open when asking what else the standard library covers in these examples. [Std misc: overview](std-misc.md).
- Open when ten threads should each print their number. [Threads with `spawn` and `join`](threads.md).
- Open when summing digits of a text in parallel segments. [Testcase: map-reduce with threads](map-reduce.md).
- Open when three threads should send their ids to one receiver. [Channels with `mpsc`](channels.md).
- Open when building a file path with `join` and `push`, or turning it into a string. [Path: `Path` and `PathBuf`](path.md).
- Open when a file should be read into a string and its errors shown with the path. [File I/O: `open`](opening-a-file-to-read.md).
- Open when an existing file should be truncated and text written to it. [`create`: writing a new file](create.md).
- Open when a simple version that loads the whole file should become a buffered iterator. [`read_lines`: reading a file line by line](read-lines.md).
- Open when running a command such as `rustc --version` and reading what it printed. [Child processes with `Command` and `Output`](child-processes.md).
- Open when writing to a running command's `stdin` and reading its `stdout`. [Pipes to and from a child process](pipes.md).
- Open when the program should pause until a command such as `sleep 5` has finished. [Wait for a child process with `Child::wait`](wait.md).
- Open when making folders, links and files, listing a directory or removing them like shell commands. [Filesystem Operations with `std::fs`](filesystem-operations.md).
- Open when the program's name and its arguments should be printed, or a crate for arguments is wanted. [Program arguments with `std::env::args`](program-arguments.md).
- Open when a small tool accepts `increase 42` or prints its usage. [Argument parsing with `match`](argument-parsing.md).
- Open when a complex square root from a C library should be called through a safe wrapper. [Foreign Function Interface with `libm`](foreign-function-interface.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
