# SemVer: `repr` attributes and type layout

- Open when checking whether a type promises a layout at all, or which changes are free because it does not. [Major: changing the alignment, layout, or size of a well-defined type](well-defined-type-layout.md).
- Open when extending a type shared with C and checking the conditions under which that stays compatible. [Minor: `repr(C)` types with a changed private field or a new enum variant](extending-repr-c-types.md).
- Open when a struct, union or enum gains or loses its C-compatible representation. [Adding `repr(C)` is minor, removing `repr(C)` is major](adding-and-removing-repr-c.md).
- Open when an enum gains or loses a primitive representation such as `repr(i32)`. [Adding `repr(<int>)` to an enum is minor, removing it is major](adding-and-removing-repr-int.md).
- Open when a single-field wrapper gains or loses the guarantee that it has the layout of its field. [Adding `repr(transparent)` is minor, removing it is major](adding-and-removing-repr-transparent.md).
- Open when packing a published struct could make references to its fields invalid or change its alignment. [Major: adding `repr(packed)` or changing the N of `repr(packed(N))`](adding-or-changing-repr-packed.md).
- Open when a type gains or loses a minimum alignment, including use inside a `repr(packed)` type. [Major: adding or removing `repr(align)`](adding-and-removing-repr-align.md).
- Open when a packed type goes back to normal layout, which can also change how closures capture its fields. [Major: removing `repr(packed)` from a struct or union](removing-repr-packed.md).
- Open when raising or lowering an existing alignment number. [Major: changing the value N of `repr(align(N))` if that changes the alignment](changing-the-value-of-repr-align.md).
- Open when fields of an FFI struct are rearranged. [Major: changing the order of public fields of a `repr(C)` type](order-of-public-repr-c-fields.md).
- Open when switching an enum from one integer type to another, such as `u16` to `u8`. [Major: changing the primitive representation of a `repr(<int>)` enum](changing-repr-int.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
