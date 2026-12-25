# `std::fs::FileTimes`: `new`, `set_accessed` and `set_modified`

```rust
#[must_use = "must be applied to a file via `File::set_times` to have any effect"]
pub struct FileTimes(/* private fields */);
```

`std::fs::FileTimes`. Stable since 1.75.0.

Representation of the various timestamps on a file.

## `new`

```rust
pub fn new() -> Self
```

`impl FileTimes`. Stable since 1.75.0.

Creates a new `FileTimes` with no times set.

Using the resulting `FileTimes` in [`File::set_times`](file-struct/set-times-and-set-modified.md#set_times) will not modify any timestamps.

## `set_accessed`

```rust
pub fn set_accessed(self, t: SystemTime) -> Self
```

`impl FileTimes`. Stable since 1.75.0.

Set the last access time of a file.

## `set_modified`

```rust
pub fn set_modified(self, t: SystemTime) -> Self
```

`impl FileTimes`. Stable since 1.75.0.

Set the last modified time of a file.

## Trait implementations

```rust
impl Copy for FileTimes
impl Clone for FileTimes
impl Debug for FileTimes
impl Default for FileTimes
impl FileTimesExt for FileTimes
```

Source: [`fs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/fs.rs#L285).
