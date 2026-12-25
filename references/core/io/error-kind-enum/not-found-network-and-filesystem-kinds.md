# `ErrorKind` variants from `NotFound` to `WriteZero`: files, permissions, network, directories, invalid input and timeouts

## Variants

**`NotFound`**: An entity was not found, often a file.

**`PermissionDenied`**: The operation lacked the necessary privileges to complete.

**`ConnectionRefused`**: The connection was refused by the remote server.

**`ConnectionReset`**: The connection was reset by the remote server.

**`HostUnreachable`**: The remote host is not reachable.

**`NetworkUnreachable`**: The network containing the remote host is not reachable.

**`ConnectionAborted`**: The connection was aborted (terminated) by the remote server.

**`NotConnected`**: The network operation failed because it was not connected yet.

**`AddrInUse`**: A socket address could not be bound because the address is already in
use elsewhere.

**`AddrNotAvailable`**: A nonexistent interface was requested or the requested address was not
local.

**`NetworkDown`**: The system's networking is down.

**`BrokenPipe`**: The operation failed because a pipe was closed.

**`AlreadyExists`**: An entity already exists, often a file.

**`WouldBlock`**: The operation needs to block to complete, but the blocking operation was
requested to not occur.

**`NotADirectory`**: A filesystem object is, unexpectedly, not a directory.

For example, a filesystem path was specified where one of the intermediate directory
components was, in fact, a plain file.

**`IsADirectory`**: The filesystem object is, unexpectedly, a directory.

A directory was specified when a non-directory was expected.

**`DirectoryNotEmpty`**: A non-empty directory was specified where an empty directory was expected.

**`ReadOnlyFilesystem`**: The filesystem or storage medium is read-only, but a write operation was attempted.

**`FilesystemLoop`**: Loop in the filesystem or IO subsystem; often, too many levels of symbolic links.

There was a loop (or excessively long chain) resolving a filesystem object
or file IO object.

On Unix this is usually the result of a symbolic link loop; or, of exceeding the
system-specific limit on the depth of symlink traversal.

Nightly-only: `io_error_more`.

**`StaleNetworkFileHandle`**: Stale network file handle.

With some network filesystems, notably NFS, an open file (or directory) can be invalidated
by problems with the network or server.

**`InvalidInput`**: A parameter was incorrect.

**`InvalidData`**: Data not valid for the operation were encountered.

Unlike [`InvalidInput`](error-kind-enum.md), this typically means that the operation
parameters were valid, however the error was caused by malformed
input data.

For example, a function that reads a file into a string will error with
`InvalidData` if the file's contents are not valid UTF-8.

**`TimedOut`**: The I/O operation's timeout expired, causing it to be canceled.

**`WriteZero`**: An error returned when an operation could not be completed because a
call to [`write`](../write-trait/write.md) returned [`Ok(0)`](../../result/result-enum/result-enum.md).

This typically means that an operation could only succeed if it wrote a
particular number of bytes but only a smaller number of bytes could be
written.

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/error.rs#L769).
