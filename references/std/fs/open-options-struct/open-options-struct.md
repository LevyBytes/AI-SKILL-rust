# `std::fs::OpenOptions` struct

`std::fs::OpenOptions`.

```rust
pub struct OpenOptions(/* private fields */);
```

Stable since 1.0.0.

Options and flags which can be used to configure how a file is opened.

This builder exposes the ability to configure how a [`File`](../file-struct/file-struct.md) is opened and
what operations are permitted on the open file. The [`File::open`](../file-struct/open-and-open-buffered.md#open) and
[`File::create`](../file-struct/create-and-create-buffered.md#create) methods are aliases for commonly used options using this
builder.

Generally speaking, when using `OpenOptions`, you'll first call
[`OpenOptions::new`](new.md), then chain calls to methods to set each option, then
call [`OpenOptions::open`](open.md), passing the path of the file you're trying to
open. This will give you a [`io::Result`](../../../core/io/result-alias.md) with a [`File`](../file-struct/file-struct.md) inside that you
can further operate on.

## Examples

Opening a file to read:

```rust,no_run
use std::fs::OpenOptions;

let file = OpenOptions::new().read(true).open("foo.txt");
```

Opening a file for both reading and writing, as well as creating it if it
doesn't exist:

```rust,no_run
use std::fs::OpenOptions;

let file = OpenOptions::new()
            .read(true)
            .write(true)
            .create(true)
            .open("foo.txt");
```

## Trait implementations

```rust
impl Clone for OpenOptions
impl Debug for OpenOptions
impl OpenOptionsExt for OpenOptions
impl OpenOptionsExt2 for OpenOptions
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L279).
