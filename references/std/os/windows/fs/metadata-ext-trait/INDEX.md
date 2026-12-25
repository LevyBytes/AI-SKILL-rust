# `std::os::windows::fs::MetadataExt` trait, with its methods

- Open when `file_attributes` or a sister method is not found because its trait is not in scope, or the trait's stability is in question. [`std::os::windows::fs::MetadataExt` trait](metadata-ext-trait.md).
- Open when code on Windows reads the `dwFileAttributes` bits of a file from its metadata. [`std::os::windows::fs::MetadataExt`: `file_attributes`](file-attributes.md).
- Open when code on Windows needs the 100-nanosecond `FILETIME` count of when a file was created. [`std::os::windows::fs::MetadataExt`: `creation_time`](creation-time.md).
- Open when code on Windows needs the `FILETIME` count of when a file was last read, or the filesystem does not support that time. [`std::os::windows::fs::MetadataExt`: `last_access_time`](last-access-time.md).
- Open when code on Windows needs the `FILETIME` count of when a file was last written. [`std::os::windows::fs::MetadataExt`: `last_write_time`](last-write-time.md).
- Open when code on Windows must know when a file's metadata last changed, such as a rename or new attributes. [`std::os::windows::fs::MetadataExt`: `change_time`](change-time.md).
- Open when code on Windows reads a file's length in bytes from the `nFileSize` fields. [`std::os::windows::fs::MetadataExt`: `file_size`](file-size.md).
- Open when code on Windows must tell whether two paths are the same file, or count its hard links. [`std::os::windows::fs::MetadataExt`: `volume_serial_number`, `file_index` and `number_of_links`](volume-file-index-and-link-count.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
