# `std::path::Path` struct and its methods

- Open when a first example of reading a path's parent, stem and extension is wanted, or asking why `Path` always stands behind a reference. [`std::path::Path` struct](path-struct.md).
- Open when a `&str`, `String` or `OsStr` should be used as a path without copying. [`Path`: `new`](new.md).
- Open when a parent directory, file name, stem, extension, relative rest or single components must be taken from a path. [`Path`: taking a path apart](splitting/INDEX.md).
- Open when a new `PathBuf` should be made from a path by joining a child or changing its name, extension or trailing slash. [`Path`: deriving new paths](building/INDEX.md).
- Open when a borrowed path must become text, an `OsStr`, a `PathBuf`, or a boxed or shared path. [`Path`: conversions to strings and owned paths](conversions/INDEX.md).
- Open when testing whether a path starts at a root, where a Windows path such as `\temp` or `c:temp` is a special case. [`Path`: `is_absolute`, `is_relative` and `has_root`](is-absolute-is-relative-and-has-root.md).
- Open when checking whether a path lies below a directory or ends in given components; whole components are compared, not text. [`Path`: `starts_with` and `ends_with`](starts-with-and-ends-with.md).
- Open when an empty path needs its own handling. [`Path`: `is_empty`](is-empty.md).
- Open when `.` and `..` or a relative start must go, and choosing whether symbolic links are resolved and the file must exist. [`Path`: `canonicalize`, `absolute` and `normalize_lexically`](canonicalize-absolute-and-normalize.md).
- Open when a path must be checked on disk: whether it exists, what it is, its metadata, link target or entries. [`Path`: asking the filesystem](filesystem-queries/INDEX.md).
- Open when a bound such as `AsRef<Path>`, `Hash`, `Ord` or a comparison with `OsStr` or `Cow` depends on this type. [Traits implemented by `Path`: conversion and comparison](conversion-and-comparison-traits.md).
- Open when printing a path with `{:?}` or looping over `&Path` directly. [Traits implemented by `Path`: `Debug` and `IntoIterator`](debug-and-into-iterator-traits.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
