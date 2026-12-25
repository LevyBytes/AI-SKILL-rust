# `std::os::unix::fs::OpenOptionsExt`: `mode` and `custom_flags`

```rust
pub trait OpenOptionsExt
```

`std::os::unix::fs::OpenOptionsExt`. Stable since 1.1.0.

Unix-specific extensions to [`fs::OpenOptions`](../../../fs/open-options-struct/open-options-struct.md).

## `mode`

```rust
fn mode(&mut self, mode: u32) -> &mut Self
```

Required. Stable since 1.1.0.

Sets the mode bits that a new file will be created with.

If a new file is created as part of an `OpenOptions::open` call then this
specified `mode` will be used as the permission bits for the new file.
If no `mode` is set, the default of `0o666` will be used.
The operating system masks out bits with the system's `umask`, to produce
the final permissions.

### Examples

```rust,ignore
use std::fs::OpenOptions;
use std::os::unix::fs::OpenOptionsExt;

# fn main() {
let mut options = OpenOptions::new();
options.mode(0o644); // Give read/write for owner and read for others.
let file = options.open("foo.txt");
# }
```

## `custom_flags`

```rust
fn custom_flags(&mut self, flags: i32) -> &mut Self
```

Required. Stable since 1.10.0.

Pass custom flags to the `flags` argument of `open`.

The bits that define the access mode are masked out with `O_ACCMODE`, to
ensure they do not interfere with the access mode set by Rust's options.

Custom flags can only set flags, not remove flags set by Rust's options.
This function overwrites any previously-set custom flags.

### Examples

```rust,ignore
# mod libc { pub const O_NOFOLLOW: i32 = 0; }
use std::fs::OpenOptions;
use std::os::unix::fs::OpenOptionsExt;

# fn main() {
let mut options = OpenOptions::new();
options.write(true);
options.custom_flags(libc::O_NOFOLLOW);
let file = options.open("foo.txt");
# }
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/fs.rs#L487).
