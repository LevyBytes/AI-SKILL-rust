# `std::path::Prefix` enum

`std::path::Prefix`.

```rust
pub enum Prefix<'a> {
    Verbatim(&'a OsStr),
    VerbatimUNC(&'a OsStr, &'a OsStr),
    VerbatimDisk(u8),
    DeviceNS(&'a OsStr),
    UNC(&'a OsStr, &'a OsStr),
    Disk(u8),
}
```

Stable since 1.0.0.

Windows path prefixes, e.g., `C:` or `\\server\share`.

Windows uses a variety of path prefix styles, including references to drive
volumes (like `C:`), network shared folders (like `\\server\share`), and
others. In addition, some path prefixes are "verbatim" (i.e., prefixed with
`\\?\`), in which case `/` is *not* treated as a separator and essentially
no normalization is performed.

## Examples

```rust
use std::path::{Component, Path, Prefix};
use std::path::Prefix::*;
use std::ffi::OsStr;

fn get_path_prefix(s: &str) -> Prefix<'_> {
    let path = Path::new(s);
    match path.components().next().unwrap() {
        Component::Prefix(prefix_component) => prefix_component.kind(),
        _ => panic!(),
    }
}

# if cfg!(windows) {
assert_eq!(Verbatim(OsStr::new("pictures")),
           get_path_prefix(r"\\?\pictures\kittens"));
assert_eq!(VerbatimUNC(OsStr::new("server"), OsStr::new("share")),
           get_path_prefix(r"\\?\UNC\server\share"));
assert_eq!(VerbatimDisk(b'C'), get_path_prefix(r"\\?\c:\"));
assert_eq!(DeviceNS(OsStr::new("BrainInterface")),
           get_path_prefix(r"\\.\BrainInterface"));
assert_eq!(UNC(OsStr::new("server"), OsStr::new("share")),
           get_path_prefix(r"\\server\share"));
assert_eq!(Disk(b'C'), get_path_prefix(r"C:\Users\Rust\Pictures\Ferris"));
# }
```

## Variants

**`Verbatim`**: Verbatim prefix, e.g., `\\?\cat_pics`.

Verbatim prefixes consist of `\\?\` immediately followed by the given
component.

**`VerbatimUNC`**: Verbatim prefix using Windows' _**U**niform **N**aming **C**onvention_,
e.g., `\\?\UNC\server\share`.

Verbatim UNC prefixes consist of `\\?\UNC\` immediately followed by the
server's hostname and a share name.

**`VerbatimDisk`**: Verbatim disk prefix, e.g., `\\?\C:`.

Verbatim disk prefixes consist of `\\?\` immediately followed by the
drive letter and `:`.

**`DeviceNS`**: Device namespace prefix, e.g., `\\.\COM42`.

Device namespace prefixes consist of `\\.\` (possibly using `/`
instead of `\`), immediately followed by the device name.

**`UNC`**: Prefix using Windows' _**U**niform **N**aming **C**onvention_, e.g.
`\\server\share`.

UNC prefixes consist of the server's hostname and a share name.

**`Disk`**: Prefix `C:` for the given disk drive.

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L152).
