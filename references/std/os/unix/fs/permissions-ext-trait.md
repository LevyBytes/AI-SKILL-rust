# `std::os::unix::fs::PermissionsExt`: `mode`, `set_mode` and `from_mode`

```rust
pub trait PermissionsExt
```

`std::os::unix::fs::PermissionsExt`. Stable since 1.1.0.

Unix-specific extensions to [`fs::Permissions`](../../../fs/permissions-struct/permissions-struct.md).

## Examples

The full example is in [permissions-ext-trait-example.rs](../../../../../assets/std/permissions-ext-trait-example.rs), 52 lines. It is marked `ignore` upstream.

```rust,ignore
use std::fs::Permissions;
use std::os::unix::fs::PermissionsExt;

// read/write for owner and read for others
let my_mode = 0o644;
let mut permissions = Permissions::from_mode(my_mode);
assert_eq!(permissions.mode(), my_mode);

// read/write/execute for owner
let other_mode = 0o700;
permissions.set_mode(other_mode);
assert_eq!(permissions.mode(), other_mode);
```

## `mode`

```rust
fn mode(&self) -> u32
```

Required. Stable since 1.1.0.

Returns the mode permission bits

## `set_mode`

```rust
fn set_mode(&mut self, mode: u32)
```

Required. Stable since 1.1.0.

Sets the mode permission bits.

## `from_mode`

```rust
fn from_mode(mode: u32) -> Self
```

Required. Stable since 1.1.0.

Creates a new instance from the given mode permission bits.

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/fs.rs#L455).
