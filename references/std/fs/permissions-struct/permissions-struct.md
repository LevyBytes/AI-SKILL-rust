# `std::fs::Permissions` struct

`std::fs::Permissions`.

```rust
pub struct Permissions(/* private fields */);
```

Stable since 1.0.0.

Representation of the various permissions on a file.

This module only currently provides one bit of information,
[`Permissions::readonly`](readonly.md), which is exposed on all currently supported
platforms. Unix-specific functionality, such as mode bits, is available
through the [`PermissionsExt`](../../os/unix/fs/permissions-ext-trait.md) trait.

## Trait implementations

```rust
impl Clone for Permissions
impl StructuralPartialEq for Permissions
impl PartialEq for Permissions
impl Eq for Permissions
impl Debug for Permissions
impl PermissionsExt for Permissions
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L298).
