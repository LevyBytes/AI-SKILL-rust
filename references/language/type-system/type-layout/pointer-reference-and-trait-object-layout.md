# Pointers and references layout, and trait object layout

## Pointers and references layout

r[layout.pointer]

r[layout.pointer.intro]
Pointers and references have the same layout. Mutability of the pointer or reference does not change the layout.

r[layout.pointer.thin]
Pointers to sized types have the same size and alignment as `usize`.

r[layout.pointer.unsized]
Pointers to unsized types are sized. The size and alignment of a pointer to an unsized type are each guaranteed to be greater than or equal to those of a pointer to a sized type.

> [!NOTE]
> Though you should not rely on this, all pointers to DSTs are currently twice the size of the size of `usize` and have the same alignment.

## Trait object layout

r[layout.trait-object]

Trait objects have the same layout as the value the trait object is of.

> [!NOTE]
> This is about the raw trait object types, not pointers (`&dyn Trait`, `Box<dyn Trait>`, etc.) to trait objects.

Source: [`type-layout`](https://doc.rust-lang.org/1.100.1/reference/type-layout.html#pointers-and-references-layout).
