# `std::os::unix::fs::DirBuilderExt`: `mode`

```rust
pub trait DirBuilderExt
```

`std::os::unix::fs::DirBuilderExt`. Stable since 1.6.0.

Unix-specific extensions to [`fs::DirBuilder`](../../../fs/dir-builder-struct.md).

## `mode`

```rust
fn mode(&mut self, mode: u32) -> &mut Self
```

Required. Stable since 1.6.0.

Sets the mode to create new directories with. This option defaults to
0o777.

### Examples

```rust,ignore
use std::fs::DirBuilder;
use std::os::unix::fs::DirBuilderExt;

let mut builder = DirBuilder::new();
builder.mode(0o755);
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/fs.rs#L1106).
