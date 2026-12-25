# `std::mem::size_of`: size of `#[repr(C)]` structs, enums and unions

## Size of `#[repr(C)]` items

The `C` representation for items has a defined layout. With this layout,
the size of items is also stable as long as all fields have a stable size.

### Size of Structs

For `struct`s, the size is determined by the following algorithm.

For each field in the struct ordered by declaration order:

1. Add the size of the field.
2. Round up the current size to the nearest multiple of the next field's [alignment](align-of-and-align-of-val.md#align_of).

Finally, round the size of the struct to the nearest multiple of its [alignment](align-of-and-align-of-val.md#align_of).
The alignment of the struct is usually the largest alignment of all its
fields; this can be changed with the use of `repr(align(N))`.

Unlike `C`, zero sized structs are not rounded up to one byte in size.

### Size of Enums

Enums that carry no data other than the discriminant have the same size as C enums
on the platform they are compiled for.

### Size of Unions

The size of a union is the size of its largest field.

Unlike `C`, zero sized unions are not rounded up to one byte in size.

Source: [`mem`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/mod.rs#L375).
