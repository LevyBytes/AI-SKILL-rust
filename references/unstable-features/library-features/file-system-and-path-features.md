# Unstable library features: files, folders, paths and `OsStr`

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `const_path_separators` | `path::SEPARATORS_STR`, `path::SEPARATORS` | [#153106](https://github.com/rust-lang/rust/issues/153106) |
| `dir_entry_ext2` | `os::unix::fs::DirEntryExt2`, `DirEntryExt2::file_name_ref`, `DirEntry::file_name_ref` | [#85573](https://github.com/rust-lang/rust/issues/85573) |
| `dirfd` | `Dir::as_raw_handle`, `Dir::open_with`, `Dir::as_handle` and 18 more | [#120426](https://github.com/rust-lang/rust/issues/120426) |
| `file_buffered` | `File::open_buffered`, `File::create_buffered` | [#130804](https://github.com/rust-lang/rust/issues/130804) |
| `junction_point` | `os::windows::fs::junction_point` | [#121709](https://github.com/rust-lang/rust/issues/121709) |
| `normalize_lexically` | `NormalizeError::fmt`, `path::Path::normalize_lexically`, `NormalizeError::eq` and 1 more | [#134694](https://github.com/rust-lang/rust/issues/134694) |
| `os_str_slice` | `ffi::os_str::OsStr::slice_encoded_bytes` | [#118485](https://github.com/rust-lang/rust/issues/118485) |
| `os_str_split_at` | `ffi::os_str::OsStr::split_at_checked`, `OsStr::split_at` | none |
| `os_string_truncate` | `OsString::truncate` | [#133262](https://github.com/rust-lang/rust/issues/133262) |
| `path_absolute_method` | `Path::absolute` | [#153328](https://github.com/rust-lang/rust/issues/153328) |
| `path_trailing_sep` | `PathBuf::set_trailing_sep`, `path::Path::trim_trailing_sep`, `path::Path::with_trailing_sep` and 3 more | [#142503](https://github.com/rust-lang/rust/issues/142503) |
| `read_buf_at` | `FileExt::read_buf_exact_at`, `FileExt::seek_read_buf`, `FileExt::read_buf_at` | [#140771](https://github.com/rust-lang/rust/issues/140771) |
| `seek_read_exact_seek_write_all` | `FileExt::seek_read_exact`, `FileExt::seek_write_all` | [#162868](https://github.com/rust-lang/rust/issues/162868) |
| `set_permissions_nofollow` | `fs::set_permissions_nofollow` | [#141607](https://github.com/rust-lang/rust/issues/141607) |
| `unix_file_vectored_at` | `FileExt::read_vectored_at`, `FileExt::write_vectored_at` | [#89517](https://github.com/rust-lang/rust/issues/89517) |
| `unix_mkfifo` | `os::unix::fs::mkfifo` | [#139324](https://github.com/rust-lang/rust/issues/139324) |
| `wasi_ext` | `DirEntryExt::ino`, `File::read_at`, `File::write_at` and 32 more | [#71213](https://github.com/rust-lang/rust/issues/71213) |
| `windows_by_handle` | `MetadataExt::number_of_links`, `MetadataExt::file_index`, `MetadataExt::volume_serial_number` | [#63010](https://github.com/rust-lang/rust/issues/63010) |
| `windows_change_time` | `MetadataExt::change_time` | [#121478](https://github.com/rust-lang/rust/issues/121478) |
| `windows_freeze_file_times` | `OpenOptions::freeze_last_access_time`, `os::windows::fs::OpenOptionsExt2`, `OpenOptions::freeze_last_write_time` and 2 more | [#149715](https://github.com/rust-lang/rust/issues/149715) |
| `windows_permissions_ext` | `Permissions::set_file_attributes`, `os::windows::fs::PermissionsExt`, `PermissionsExt::file_attributes` and 4 more | [#152956](https://github.com/rust-lang/rust/issues/152956) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
