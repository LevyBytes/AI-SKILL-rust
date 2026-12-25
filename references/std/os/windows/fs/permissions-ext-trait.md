# `std::os::windows::fs::PermissionsExt`: `file_attributes`, `set_file_attributes` and `from_file_attributes`

```rust
pub trait PermissionsExt
```

`std::os::windows::fs::PermissionsExt`. Nightly-only: `windows_permissions_ext`.

Windows-specific extensions to [`fs::Permissions`](../../../fs/permissions-struct/permissions-struct.md). This extension trait
provides extra utilities to shows what Windows file attributes are enabled
in [`Permissions`](../../../fs/permissions-struct/permissions-struct.md) and to manually set file attributes on [`Permissions`](../../../fs/permissions-struct/permissions-struct.md).

See Microsoft's [`File Attribute Constants`](https://learn.microsoft.com/en-us/windows/win32/fileio/file-attribute-constants) page to know what file
attribute metadata are defined and stored on Windows files.

## Example

```rust,no_run
#![feature(windows_permissions_ext)]
use std::fs::Permissions;
use std::os::windows::fs::PermissionsExt;

const FILE_ATTRIBUTE_SYSTEM: u32 = 0x4;
const FILE_ATTRIBUTE_ARCHIVE: u32 = 0x20;
let my_file_attr = FILE_ATTRIBUTE_SYSTEM | FILE_ATTRIBUTE_ARCHIVE;
let mut permissions = Permissions::from_file_attributes(my_file_attr);
assert_eq!(permissions.file_attributes(), my_file_attr);

const FILE_ATTRIBUTE_HIDDEN: u32 = 0x2;
let new_file_attr = permissions.file_attributes() | FILE_ATTRIBUTE_HIDDEN;
permissions.set_file_attributes(new_file_attr);
assert_eq!(permissions.file_attributes(), new_file_attr);
```

## `file_attributes`

```rust
fn file_attributes(&self) -> u32
```

Required. Nightly-only: `windows_permissions_ext`.

Returns the file attribute bits.

## `set_file_attributes`

```rust
fn set_file_attributes(&mut self, mask: u32)
```

Required. Nightly-only: `windows_permissions_ext`.

Sets the file attribute bits.

## `from_file_attributes`

```rust
fn from_file_attributes(mask: u32) -> Self
```

Required. Nightly-only: `windows_permissions_ext`.

Creates a new instance from the given file attribute bits.

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/fs.rs#L525).
