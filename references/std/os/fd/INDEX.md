# `std::os::fd` module

- Open when asking on which platforms file descriptor types are available. [`std::os::fd` module](fd-module.md).
- Open when code owns a Unix descriptor and must duplicate, convert or close it. [`std::os::fd::OwnedFd` struct and its methods](owned-fd-struct/INDEX.md).
- Open when a descriptor is used for a limited lifetime without being closed, or a borrowed one must be duplicated with `try_clone_to_owned`. [`std::os::fd::BorrowedFd` struct](borrowed-fd-struct.md).
- Open when a function should accept anything that holds an open descriptor and borrow it safely. [`std::os::fd::AsFd` trait](as-fd-trait.md).
- Open when passing a file's or socket's descriptor number to a C call without giving up ownership. [`std::os::fd::AsRawFd` trait and the `RawFd` type alias](as-raw-fd-trait.md).
- Open when a descriptor number from C or a parent process must become a `File`, socket or other owning type. [`std::os::fd::FromRawFd` trait](from-raw-fd-trait.md).
- Open when handing a descriptor over to C code that will close it, so that Rust no longer does. [`std::os::fd::IntoRawFd` trait](into-raw-fd-trait.md).
- Open when a signal handler, allocator or `pre_exec` closure needs the standard stream descriptors without the locks and buffers of `std::io`. [`std::os::fd`: the `STDIN`, `STDOUT` and `STDERR` constants](stdin-stdout-and-stderr-constants.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
