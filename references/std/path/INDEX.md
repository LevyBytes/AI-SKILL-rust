# `std::path` module

- Open when two paths compare as equal or different unexpectedly, or the types `Path`, `PathBuf` and `Component` need an overview. [`std::path` module: case sensitivity and normalization](path-module.md).
- Open when a borrowed path is inspected, split, converted, extended or checked on disk. [`std::path::Path` struct and its methods](path-struct/INDEX.md).
- Open when an owned path is built up, changed in place or converted. [`std::path::PathBuf` struct and its methods](path-buf-struct/INDEX.md).
- Open when matching the parts of a path: `Prefix`, `RootDir`, `CurDir`, `ParentDir` and `Normal`. [`std::path::Component` enum](component-enum.md).
- Open when one part of a path must become a string slice again. [`Component`: `as_os_str`](component-as-os-str.md).
- Open when stepping through a path's components from either end and turning the rest back into a `Path`. [`std::path::Components`: the iterator and `as_path`](components-struct.md).
- Open when stepping through a path's parts as `OsStr` and turning the rest back into a `Path`. [`std::path::Iter`: the iterator and `as_path`](iter-struct.md).
- Open when naming or storing the iterator that `Path::ancestors` returns. [`std::path::Ancestors` struct](ancestors-struct.md).
- Open when a relative path must be made absolute although it may not exist, and symbolic links should stay unresolved. [`std::path::absolute` function](absolute-function.md).
- Open when code needs the platform's `/` or `\` as a `char` or `&str`, or must test whether a character splits path components. [`std::path`: `MAIN_SEPARATOR`, `SEPARATORS`, their `_STR` forms and `is_separator`](separators-and-is-separator.md).
- Open when naming the value that `Path::display` returns, or asking how a path that is not valid Unicode is printed. [`std::path::Display` struct](display-struct.md).
- Open when a Windows path starts with a drive or server name and its parsed kind or original text is needed. [`std::path::PrefixComponent` struct](prefix-component-struct.md).
- Open when a Windows path may start with a drive, a network share or `\\?\`. [`std::path::Prefix` enum and its methods](prefix-enum/INDEX.md).
- Open when handling a path that is not below the base given to `strip_prefix`. [`std::path::StripPrefixError` struct](strip-prefix-error-struct.md).
- Open when handling a path whose `..` parts would climb above its start. [`std::path::NormalizeError` struct](normalize-error-struct.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
