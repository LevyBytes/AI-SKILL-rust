# `std::os::windows::process` module

- Open when a child on Windows needs creation flags, a hidden window, literal command line text, a desktop or control over inherited handles. [`std::os::windows::process::CommandExt` trait, with its methods](command-ext-trait/INDEX.md).
- Open when a program on Windows builds an exit status from a 32-bit number, ends with such a number, or resumes a suspended child. [`std::os::windows::process`: `ExitStatusExt::from_raw`, `ExitCodeExt::from_raw` and `ChildExt::main_thread_handle`](exit-codes-and-main-thread-handle.md).
- Open when a child on Windows needs extended startup attributes passed to `spawn_with_attributes`. [`std::os::windows::process::ProcThreadAttributeList` struct](proc-thread-attribute-list-struct.md).
- Open when adding attributes one by one to the list that a Windows child is started with. [`std::os::windows::process::ProcThreadAttributeListBuilder`: `attribute`, `raw_attribute` and `finish`](proc-thread-attribute-list-builder-struct.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
