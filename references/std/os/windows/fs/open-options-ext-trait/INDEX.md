# `std::os::windows::fs::OpenOptionsExt` trait and its methods

- Open when `share_mode` or a sister method is not found because its trait is not in scope, or the trait's stability is in question. [`std::os::windows::fs::OpenOptionsExt` trait](open-options-ext-trait.md).
- Open when a file on Windows must be opened with exact `dwDesiredAccess` rights, for example only to query its attributes. [`std::os::windows::fs::OpenOptionsExt`: `access_mode`](access-mode.md).
- Open when other processes on Windows must be kept from reading, writing or deleting a file while it is open. [`std::os::windows::fs::OpenOptionsExt`: `share_mode`](share-mode.md).
- Open when a file on Windows must be opened with extra flags such as `FILE_FLAG_DELETE_ON_CLOSE`. [`std::os::windows::fs::OpenOptionsExt`: `custom_flags`](custom-flags.md).
- Open when a file created on Windows must be hidden or carry other file attributes from the start. [`std::os::windows::fs::OpenOptionsExt`: `attributes`](attributes.md).
- Open when opening a named pipe or a path from the user on Windows must not let the server impersonate the client. [`std::os::windows::fs::OpenOptionsExt`: `security_qos_flags`](security-qos-flags.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
