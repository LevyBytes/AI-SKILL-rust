# `Path`: conversions to strings and owned paths

- Open when the text of a path is needed as an `OsStr`, to read or to change in place. [`Path`: `as_os_str` and `as_mut_os_str`](as-os-str-and-as-mut-os-str.md).
- Open when a path must become text, and a name that is not valid Unicode should be reported or replaced. [`Path`: `to_str` and `to_string_lossy`](to-str-and-to-string-lossy.md).
- Open when a borrowed or boxed path must become an owned `PathBuf`. [`Path`: `to_path_buf` and `into_path_buf`](to-path-buf-and-into-path-buf.md).
- Open when printing a path in a message with `{}`. [`Path`: `display`](display.md).
- Open when a `Box<Path>` or `Arc<Path>` must be passed as a plain `&Path`. [`Path`: `as_path`](as-path.md).
- Open when a borrowed path or a `PathBuf` should be stored in a box. [`Path`: conversions with `Box<Path>`](to-boxed-path.md).
- Open when a borrowed path should be shared between owners or threads. [`Path`: conversions into `Cow<Path>`, `Arc<Path>` and `Rc<Path>`](to-cow-arc-and-rc.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
