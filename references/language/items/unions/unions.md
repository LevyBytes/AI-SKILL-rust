# Unions: declaration and allowed field types

r[items.union]

r[items.union.syntax]

```grammar,items
Union ->
    `union` IDENTIFIER GenericParams? WhereClause? `{` StructFields? `}`
```

r[items.union.intro]
A union declaration uses the same syntax as a struct declaration, except with `union` in place of `struct`.

r[items.union.namespace]
A union declaration defines the given name in the [type namespace](../../names/namespaces.md) of the module or block where it is located.

```rust
#[repr(C)]
union MyUnion {
    f1: u32,
    f2: f32,
}
```

r[items.union.common-storage]
The key property of unions is that all fields of a union share common storage. As a result, writes to one field of a union can overwrite its other fields, and size of a union is determined by the size of its largest field.

r[items.union.field-restrictions]
Union field types are restricted to the following subset of types:

r[items.union.field-copy]

- `Copy` types

r[items.union.field-references]

- References (`&T` and `&mut T` for arbitrary `T`)

r[items.union.field-manually-drop]

- `ManuallyDrop<T>` (for arbitrary `T`)

r[items.union.field-tuple]

- Tuples and arrays containing only allowed union field types

r[items.union.drop]
This restriction ensures, in particular, that union fields never need to be dropped. Like for structs and enums, it is possible to `impl Drop` for a union to manually define what happens when it gets dropped.

r[items.union.fieldless]
Unions without any fields are not accepted by the compiler, but can be accepted by macros.

Source: [`unions`](https://doc.rust-lang.org/1.100.1/reference/items/unions.html).
