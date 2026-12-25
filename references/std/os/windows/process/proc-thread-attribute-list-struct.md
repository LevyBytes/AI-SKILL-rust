# `std::os::windows::process::ProcThreadAttributeList` struct

```rust
pub struct ProcThreadAttributeList<'a> { /* private fields */ }
```

`std::os::windows::process::ProcThreadAttributeList`. Nightly-only: `windows_process_extensions_raw_attribute`.

A wrapper around windows [`ProcThreadAttributeList`](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-initializeprocthreadattributelist).

## `build`

```rust
pub fn build() -> ProcThreadAttributeListBuilder<'a>
```

`impl<'a> ProcThreadAttributeList<'a>`. Nightly-only: `windows_process_extensions_raw_attribute`.

Creates a new builder for constructing a `ProcThreadAttributeList`.

## `Drop` for `ProcThreadAttributeList<'a>`

```rust
impl<'a> Drop for ProcThreadAttributeList<'a> {
    fn drop(&mut self);
}
```

Nightly-only: `windows_process_extensions_raw_attribute`. Available with `cfg(windows)`.

Deletes the attribute list.

This method calls [`DeleteProcThreadAttributeList`](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-deleteprocthreadattributelist) to delete the
underlying attribute list.

## Trait implementations

```rust
impl<'a> Debug for ProcThreadAttributeList<'a>
impl<'a> Drop for ProcThreadAttributeList<'a>
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/process.rs#L502).
