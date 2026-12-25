# `IoSlice`: `advance` and `advance_slices`

## `advance`

```rust
pub fn advance(&mut self, n: usize)
```

`impl<'a> IoSlice<'a>`. Stable since 1.81.0.

Advance the internal cursor of the slice.

Also see [`IoSlice::advance_slices`](#advance_slices) to advance the cursors of multiple
buffers.

### Panics

Panics when trying to advance beyond the end of the slice.

### Examples

```rust
use std::io::IoSlice;
use std::ops::Deref;

let data = [1; 8];
let mut buf = IoSlice::new(&data);

// Mark 3 bytes as read.
buf.advance(3);
assert_eq!(buf.deref(), [1; 5].as_ref());
```

## `advance_slices`

```rust
pub fn advance_slices(bufs: &mut &mut [IoSlice<'a>], n: usize)
```

`impl<'a> IoSlice<'a>`. Stable since 1.81.0.

Advance a slice of slices.

Shrinks the slice to remove any `IoSlice`s that are fully advanced over.
If the cursor ends up in the middle of an `IoSlice`, it is modified
to start at that cursor.

For example, if we have a slice of two 8-byte `IoSlice`s, and we advance by 10 bytes,
the result will only include the second `IoSlice`, advanced by 2 bytes.

### Panics

Panics when trying to advance beyond the end of the slices.

### Examples

```rust
use std::io::IoSlice;
use std::ops::Deref;

let buf1 = [1; 8];
let buf2 = [2; 16];
let buf3 = [3; 8];
let mut bufs = &mut [
    IoSlice::new(&buf1),
    IoSlice::new(&buf2),
    IoSlice::new(&buf3),
][..];

// Mark 10 bytes as written.
IoSlice::advance_slices(&mut bufs, 10);
assert_eq!(bufs[0].deref(), [2; 14].as_ref());
assert_eq!(bufs[1].deref(), [3; 8].as_ref());
```

Source: [`io_slice.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/io_slice.rs#L247).
