# `std::os::windows::fs` module

- Open when code on Windows reads or writes a file at given offsets. [`std::os::windows::fs::FileExt` trait, with its methods](file-ext-trait/INDEX.md).
- Open when a file on Windows must be opened with its own access rights, sharing mode, flags or attributes. [`std::os::windows::fs::OpenOptionsExt` trait and its methods](open-options-ext-trait/INDEX.md).
- Open when code on Windows needs file attributes, `FILETIME` values, the file index or the link count of a file. [`std::os::windows::fs::MetadataExt` trait, with its methods](metadata-ext-trait/INDEX.md).
- Open when a program on Windows sets the creation time of a file, or reads one without changing its time stamps. [`std::os::windows::fs`: `FileTimesExt::set_created` and `OpenOptionsExt2`](file-times-ext-and-open-options-ext2-traits.md).
- Open when a file on Windows must be marked hidden, system or archive through its permissions. [`std::os::windows::fs::PermissionsExt`: `file_attributes`, `set_file_attributes` and `from_file_attributes`](permissions-ext-trait.md).
- Open when code on Windows must know whether a symbolic link is a link to a directory or to a file. [`std::os::windows::fs::FileTypeExt`: `is_symlink_dir` and `is_symlink_file`](file-type-ext-trait.md).
- Open when a program on Windows creates a link to a file or directory, or lacks the privilege for symbolic links. [`std::os::windows::fs`: `symlink_file`, `symlink_dir` and `junction_point`](symlinks-and-junction-point.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
