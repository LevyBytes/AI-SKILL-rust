# Initialization of a union, and reading and writing union fields

## Initialization of a union

r[items.union.init]

r[items.union.init.intro]
A value of a union type can be created using the same syntax that is used for struct types, except that it must specify exactly one field:

```rust
# union MyUnion { f1: u32, f2: f32 }
#
let u = MyUnion { f1: 1 };
```

r[items.union.init.result]
The expression above creates a value of type `MyUnion` and initializes the storage using field `f1`. The union can be accessed using the same syntax as struct fields:

```rust
# union MyUnion { f1: u32, f2: f32 }
#
# let u = MyUnion { f1: 1 };
let f = unsafe { u.f1 };
```

## Reading and writing union fields

r[items.union.fields]

r[items.union.fields.intro]
Unions have no notion of an "active field". Instead, every union access just interprets the storage as the type of the field used for the access.

r[items.union.fields.read]
Reading a union field reads the bits of the union at the field's type.

r[items.union.fields.offset]
Fields might have a non-zero offset (except when [the C representation](../../type-system/type-layout/repr-c-unions.md#reprc-unions) is used); in that case the bits starting at the offset of the fields are read.

r[items.union.fields.validity]
It is the programmer's responsibility to make sure that the data is valid at the field's type. Failing to do so results in [undefined behavior](../../unsafety/behavior-considered-undefined.md). For example, reading the value `3` from a field of the [boolean type](../../type-system/types/boolean-type.md) is undefined behavior. Effectively, writing to and then reading from a union with [the C representation](../../type-system/type-layout/repr-c-unions.md#reprc-unions) is analogous to a `transmute` from the type used for writing to the type used for reading.

r[items.union.fields.read-safety]
Consequently, all reads of union fields have to be placed in `unsafe` blocks:

```rust
# union MyUnion { f1: u32, f2: f32 }
# let u = MyUnion { f1: 1 };
#
unsafe {
    let f = u.f1;
}
```

Commonly, code using unions will provide safe wrappers around unsafe union field accesses.

r[items.union.fields.write-safety]
In contrast, writes to union fields are safe, since they just overwrite arbitrary data, but cannot cause undefined behavior. (Note that union field types can never have drop glue, so a union field write will never implicitly drop anything.)

Source: [`unions`](https://doc.rust-lang.org/1.100.1/reference/items/unions.html#initialization-of-a-union).
