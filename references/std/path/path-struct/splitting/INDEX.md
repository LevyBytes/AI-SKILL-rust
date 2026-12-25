# `Path`: taking a path apart

- Open when the directory that holds a file is needed. [`Path`: `parent`](parent.md).
- Open when searching upwards for a project root or configuration file. [`Path`: `ancestors`](ancestors.md).
- Open when only the last component of a path is wanted, and it may be missing when the path ends in `..`. [`Path`: `file_name`](file-name.md).
- Open when a path must be made relative to a base directory. [`Path`: `strip_prefix` and `trim_prefix`](strip-prefix-and-trim-prefix.md).
- Open when a file name must be split at its dots, for example `archive.tar.gz`. [`Path`: `file_stem`, `file_prefix` and `extension`](file-stem-file-prefix-and-extension.md).
- Open when looping over the parts of a path, with repeated slashes and `.` removed. [`Path`: `components` and `iter`](components-and-iter.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
