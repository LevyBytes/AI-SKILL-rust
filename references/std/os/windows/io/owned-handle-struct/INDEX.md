# `std::os::windows::io::OwnedHandle` struct and its methods

- Open when code owns a Windows handle that must close on drop, or needs a second one for the same object. [`std::os::windows::io::OwnedHandle` struct and `try_clone`](owned-handle-struct.md).
- Open when taking the handle out of a file or a child's pipe, or turning a handle into a `File`. [`OwnedHandle`: conversions with `File`, and from `ChildStdin`, `ChildStdout` and `ChildStderr`](conversions-with-files-and-child-pipes.md).
- Open when giving a handle to a child process as a standard stream, or taking the process handle out of a `Child`. [`OwnedHandle`: conversions into `Stdio` and the child pipe types, and from `Child`](conversions-into-stdio-and-from-child.md).
- Open when asking which types convert to and from an owned handle, such as `JoinHandle` or the pipe types. [Traits implemented by `OwnedHandle`](implemented-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
