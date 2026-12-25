# Unstable library features: reading, writing, standard streams and I/O errors

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Feature | Items it gates | Tracking issue |
| --- | --- | --- |
| `alloc_io` | `io::prelude`, `io` | [#154046](https://github.com/rust-lang/rust/issues/154046) |
| `borrowed_buf_init` | `BorrowedCursor::advance_checked`, `BorrowedBuf::is_init`, `BorrowedCursor::set_init` and 3 more | [#160476](https://github.com/rust-lang/rust/issues/160476) |
| `buf_read_has_data_left` | `BufRead::has_data_left` | [#86423](https://github.com/rust-lang/rust/issues/86423) |
| `bufreader_peek` | `BufReader::peek` | [#128405](https://github.com/rust-lang/rust/issues/128405) |
| `can_vector` | `Write::is_write_vectored`, `Read::is_read_vectored` | [#69941](https://github.com/rust-lang/rust/issues/69941) |
| `core_io` | `io::prelude`, `io` | [#154046](https://github.com/rust-lang/rust/issues/154046) |
| `core_io_borrowed_buf` | `BorrowedBuf::fmt`, `BorrowedBuf::from`, `io::borrowed_buf::BorrowedCursor::advance` and 17 more | [#117693](https://github.com/rust-lang/rust/issues/117693) |
| `core_io_internals` | no public item | none |
| `cursor_split` | `Cursor::split_mut`, `Cursor::split` | [#86369](https://github.com/rust-lang/rust/issues/86369) |
| `fd` | no public item | none |
| `internal_output_capture` | no public item | none |
| `io_const_error` | `io::error::const_error` | [#133448](https://github.com/rust-lang/rust/issues/133448) |
| `io_const_error_internals` | no public item | none |
| `io_copy_internals` | no public item | none |
| `io_error_inprogress` | no public item | [#130840](https://github.com/rust-lang/rust/issues/130840) |
| `io_error_input_output_error` | no public item | [#159066](https://github.com/rust-lang/rust/issues/159066) |
| `io_error_more` | no public item | [#86442](https://github.com/rust-lang/rust/issues/86442) |
| `io_error_too_many_open_files` | no public item | [#158319](https://github.com/rust-lang/rust/issues/158319) |
| `io_error_uncategorized` | no public item | none |
| `io_slice_as_bytes` | `IoSliceMut::into_slice`, `IoSlice::as_slice` | [#132818](https://github.com/rust-lang/rust/issues/132818) |
| `print_internals` | no public item | none |
| `raw_os_error_ty` | `io::error::RawOsError` | [#107792](https://github.com/rust-lang/rust/issues/107792) |
| `read_array` | `Read::read_array` | [#148848](https://github.com/rust-lang/rust/issues/148848) |
| `read_buf` | `BorrowedCursor::flush`, `BorrowedCursor::write_all`, `BorrowedCursor::write_vectored` and 5 more | [#78485](https://github.com/rust-lang/rust/issues/78485) |
| `read_le` | `Read::read_le`, `Read::read_be` | [#156984](https://github.com/rust-lang/rust/issues/156984) |
| `read_le_be_internals` | `io::read::FromEndianBytes` | none |
| `seek_io_take_position` | `Take::position` | [#97227](https://github.com/rust-lang/rust/issues/97227) |
| `seek_stream_len` | `Seek::stream_len` | [#59359](https://github.com/rust-lang/rust/issues/59359) |
| `stdio_fd_consts` | `os::fd::stdio::STDERR`, `os::fd::stdio::STDIN`, `os::fd::stdio::STDOUT` | [#150836](https://github.com/rust-lang/rust/issues/150836) |
| `stdio_swap` | `Stdin::replace_handle`, `os::windows::io::StdioExt`, `StdinLock::set_fd` and 41 more | [#150667](https://github.com/rust-lang/rust/issues/150667) |
| `windows_stdio` | `windows` | none |
| `write_all_vectored` | `Write::write_all_vectored` | [#70436](https://github.com/rust-lang/rust/issues/70436) |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/library-features.html), generated from source.
