# `std::os::darwin` module

- Open when code on macOS or iOS needs the `stat` fields of a file that `fs::Metadata` does not show: inode, owner, mode, links, blocks or raw timestamps. [`std::os::darwin::fs::MetadataExt` trait, with its methods](metadata-ext-trait/INDEX.md).
- Open when asking which Apple systems the module covers and why it is called Darwin. [`std::os::darwin` module](darwin-module.md).
- Open when code on macOS or iOS must change when a file was created through `File::set_times`. [`std::os::darwin::fs::FileTimesExt`: setting a creation time with `set_created`](file-times-ext-trait.md).
- Open when looking for the Objective-C class and selector types that `std` re-exports from `core`. [`std::os::darwin::objc` module](objc-module.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
