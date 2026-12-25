# `OpenOptions`: `create` and `create_new`

## `create`

```rust
pub fn create(&mut self, create: bool) -> &mut Self
```

`impl OpenOptions`. Stable since 1.0.0.

Sets the option to create a new file, or open it if it already exists.

In order for the file to be created, [`OpenOptions::write`](read-and-write.md#write) or
[`OpenOptions::append`](append.md) access must be used.

See also [`std::fs::write()`](../write-function.md) for a simple function to
create a file with some given data.

### Errors

If `.create(true)` is set without `.write(true)` or `.append(true)`,
calling [`open`](open.md) will fail with [`InvalidInput`](../../../core/io/error-kind-enum/error-kind-enum.md) error.

### Examples

```rust,no_run
use std::fs::OpenOptions;

let file = OpenOptions::new().write(true).create(true).open("foo.txt");
```

## `create_new`

```rust
pub fn create_new(&mut self, create_new: bool) -> &mut Self
```

`impl OpenOptions`. Stable since 1.9.0.

Sets the option to create a new file, failing if it already exists.

No file is allowed to exist at the target location, also no (dangling) symlink. In this
way, if the call succeeds, the file returned is guaranteed to be new.
If a file exists at the target location, creating a new file will fail with [`AlreadyExists`](../../../core/io/error-kind-enum/error-kind-enum.md)
or another error based on the situation. See [`OpenOptions::open`](open.md) for a
non-exhaustive list of likely errors.

This option is useful because it is atomic. Otherwise between checking
whether a file exists and creating a new one, the file may have been
created by another process (a [TOCTOU](../fs-module.md#time-of-check-to-time-of-use-toctou) race condition / attack).

If `.create_new(true)` is set, [`.create()`](#create) and [`.truncate()`](truncate.md) are
ignored.

The file must be opened with write or append access in order to create
a new file.

### Examples

```rust,no_run
use std::fs::OpenOptions;

let file = OpenOptions::new().write(true)
                             .create_new(true)
                             .open("foo.txt");
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L2072).
