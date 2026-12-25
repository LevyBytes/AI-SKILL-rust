# `std::os::windows::process::ProcThreadAttributeListBuilder`: `attribute`, `raw_attribute` and `finish`

```rust
pub struct ProcThreadAttributeListBuilder<'a> { /* private fields */ }
```

`std::os::windows::process::ProcThreadAttributeListBuilder`. Nightly-only: `windows_process_extensions_raw_attribute`.

Builder for constructing a [`ProcThreadAttributeList`](proc-thread-attribute-list-struct.md).

## `attribute`

```rust
pub fn attribute<T>(self, attribute: usize, value: &'a T) -> Self
```

`impl<'a> ProcThreadAttributeListBuilder<'a>`. Nightly-only: `windows_process_extensions_raw_attribute`.

Sets an attribute on the attribute list.

The `attribute` parameter specifies the raw attribute to be set, while
the `value` parameter holds the value associated with that attribute.
Please refer to the [Windows documentation](https://learn.microsoft.com/en-us/windows/win32/api/processthreadsapi/nf-processthreadsapi-updateprocthreadattribute#parameters) for a list of valid attributes.

### Note

The maximum number of attributes is the value of [`u32::MAX`](../../../../core/primitive-types/integer-types/max.md#max). If this
limit is exceeded, the call to [`Self::finish`](#finish) will return an `Error`
indicating that the maximum number of attributes has been exceeded.

### Safety Note

Remember that improper use of attributes can lead to undefined behavior
or security vulnerabilities. Always consult the documentation and ensure
proper attribute values are used.

## `raw_attribute`

```rust
pub unsafe fn raw_attribute<T>(
    self,
    attribute: usize,
    value_ptr: *const T,
    value_size: usize,
) -> Self
```

`impl<'a> ProcThreadAttributeListBuilder<'a>`. Nightly-only: `windows_process_extensions_raw_attribute`.

Sets a raw attribute on the attribute list.

This function is useful for setting attributes with pointers or sizes
that cannot be derived directly from their values.

### Safety

This function is marked as `unsafe` because it deals with raw pointers
and sizes. It is the responsibility of the caller to ensure the value
lives longer than the resulting [`ProcThreadAttributeList`](proc-thread-attribute-list-struct.md) as well as
the validity of the size parameter.

### Example

The full example is in [proc-thread-attribute-list-builder-struct-example.rs](../../../../../assets/std/proc-thread-attribute-list-builder-struct-example.rs), 60 lines.

## `finish`

```rust
pub fn finish(&self) -> Result<ProcThreadAttributeList<'a>>
```

`impl<'a> ProcThreadAttributeListBuilder<'a>`. Nightly-only: `windows_process_extensions_raw_attribute`.

Finalizes the construction of the `ProcThreadAttributeList`.

### Errors

Returns an error if the maximum number of attributes is exceeded
or if there is an I/O error during initialization.

## Trait implementations

```rust
impl<'a> Clone for ProcThreadAttributeListBuilder<'a>
impl<'a> Debug for ProcThreadAttributeListBuilder<'a>
```

Source: [`process.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/process.rs#L539).
