# `Prefix`: `is_verbatim`

```rust
#[must_use]
pub fn is_verbatim(&self) -> bool
```

`impl<'a> Prefix<'a>`. Stable since 1.0.0.

Determines if the prefix is verbatim, i.e., begins with `\\?\`.

## Examples

```rust
use std::path::Prefix::*;
use std::ffi::OsStr;

assert!(Verbatim(OsStr::new("pictures")).is_verbatim());
assert!(VerbatimUNC(OsStr::new("server"), OsStr::new("share")).is_verbatim());
assert!(VerbatimDisk(b'C').is_verbatim());
assert!(!DeviceNS(OsStr::new("BrainInterface")).is_verbatim());
assert!(!UNC(OsStr::new("server"), OsStr::new("share")).is_verbatim());
assert!(!Disk(b'C').is_verbatim());
```

Source: [`path.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/path.rs#L237).
