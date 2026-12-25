# `Layout`: appending a field with `extend` and `extend_packed`

## `extend`

```rust
pub const fn extend(&self, next: Self) -> Result<(Self, usize), LayoutError>
```

`impl Layout`. Stable since 1.44.0; const since 1.85.0.

Creates a layout describing the record for `self` followed by
`next`, including any necessary padding to ensure that `next`
will be properly aligned, but *no trailing padding*.

In order to match C representation layout `repr(C)`, you should
call `pad_to_align` after extending the layout with all fields.
(There is no way to match the default Rust representation
layout `repr(Rust)`, as it is unspecified.)

Note that the alignment of the resulting layout will be the maximum of
those of `self` and `next`, in order to ensure alignment of both parts.

Returns `Ok((k, offset))`, where `k` is layout of the concatenated
record and `offset` is the relative location, in bytes, of the
start of the `next` embedded within the concatenated record
(assuming that the record itself starts at offset 0).

On arithmetic overflow, returns `LayoutError`.

### Examples

To calculate the layout of a `#[repr(C)]` structure and the offsets of
the fields from its fields' layouts:

```rust
# use std::alloc::{Layout, LayoutError};
pub fn repr_c(fields: &[Layout]) -> Result<(Layout, Vec<usize>), LayoutError> {
    let mut offsets = Vec::new();
    let mut layout = Layout::from_size_align(0, 1)?;
    for &field in fields {
        let (new_layout, offset) = layout.extend(field)?;
        layout = new_layout;
        offsets.push(offset);
    }
    // Remember to finalize with `pad_to_align`!
    Ok((layout.pad_to_align(), offsets))
}
# // test that it works
# #[repr(C)] struct S { a: u64, b: u32, c: u16, d: u32 }
# let s = Layout::new::<S>();
# let u16 = Layout::new::<u16>();
# let u32 = Layout::new::<u32>();
# let u64 = Layout::new::<u64>();
# assert_eq!(repr_c(&[u64, u32, u16, u32]), Ok((s, vec![0, 8, 12, 16])));
```

## `extend_packed`

```rust
pub const fn extend_packed(&self, next: Self) -> Result<Self, LayoutError>
```

`impl Layout`. Stable since 1.95.0; const since 1.95.0.

Creates a layout describing the record for `self` followed by
`next` with no additional padding between the two. Since no
padding is inserted, the alignment of `next` is irrelevant,
and is not incorporated *at all* into the resulting layout.

On arithmetic overflow, returns `LayoutError`.

Source: [`layout.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/alloc/layout.rs#L500).
