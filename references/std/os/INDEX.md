# `std::os` module

- Open when code for Unix systems needs file modes and owners, signals, Unix sockets, descriptors or byte strings. [`std::os::unix` module](unix/INDEX.md).
- Open when code for Linux alone needs abstract socket names, process descriptors, `TCP_QUICKACK` or raw `stat` data. [`std::os::linux` module](linux/INDEX.md).
- Open when code for macOS, iOS or another Apple system needs raw file metadata, creation times or Objective-C types. [`std::os::darwin` module](darwin/INDEX.md).
- Open when code for Windows needs handles, file attributes, process creation flags, wide strings or Unix sockets. [`std::os::windows` module](windows/INDEX.md).
- Open when code for WASI needs file metadata, positioned reads, descriptors or byte strings. [`std::os::wasi` module](wasi/INDEX.md).
- Open when Unix or WASI code passes file descriptors around as owned, borrowed or raw values. [`std::os::fd` module](fd/INDEX.md).
- Open when old code uses `c_int`, `c_char` or another C type through `std::os::raw`. [`std::os::raw` module](raw/INDEX.md).
- Open when an item of `std::os` is not listed here because `core` defines it, such as `core::os::darwin::objc`. [`core::os`](../../core/os/INDEX.md).
- Open when only the module's path and purpose are wanted, not the part for one system. [`std::os` module](os-module.md).
- Open when code targets WASI Preview 2 and needs to know whether `std` has platform extensions for it; the module is still empty. [`std::os::wasip2` module](wasip2-module.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
