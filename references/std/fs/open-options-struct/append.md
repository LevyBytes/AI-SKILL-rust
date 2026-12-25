# `OpenOptions`: `append`

```rust
pub fn append(&mut self, append: bool) -> &mut Self
```

`impl OpenOptions`. Stable since 1.0.0.

Sets the option for the append mode.

This option, when true, means that writes will append to a file instead
of overwriting previous contents.
Note that setting `.write(true).append(true)` has the same effect as
setting only `.append(true)`.

Append mode guarantees that writes will be positioned at the current end of file,
even when there are other processes or threads appending to the same file. This is
unlike [`seek(SeekFrom::End(0))`](../../../core/io/seek-trait/seek-seek-relative-and-rewind.md) followed by `write()`, which
has a race between seeking and writing during which another writer can write, with
our `write()` overwriting their data.

Keep in mind that this does not necessarily guarantee that data appended by
different processes or threads does not interleave. The amount of data accepted a
single `write()` call depends on the operating system and file system. A
successful `write()` is allowed to write only part of the given data, so even if
you're careful to provide the whole message in a single call to `write()`, there
is no guarantee that it will be written out in full. If you rely on the filesystem
accepting the message in a single write, make sure that all data that belongs
together is written in one operation. This can be done by concatenating strings
before passing them to [`write()`](../../../core/io/write-trait/write.md).

If a file is opened with both read and append access, beware that after
opening, and after every write, the position for reading may be set at the
end of the file. So, before writing, save the current position (using
[`Seek::stream_position`](../../../core/io/seek-trait/seek-seek-relative-and-rewind.md)), and restore it before the next read.

### Note

This function doesn't create the file if it doesn't exist. Use the
[`OpenOptions::create`](create-and-create-new.md#create) method to do so.

## Examples

```rust,no_run
use std::fs::OpenOptions;

let file = OpenOptions::new().append(true).open("foo.txt");
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L2027).
