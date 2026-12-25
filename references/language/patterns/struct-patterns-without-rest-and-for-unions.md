# Struct patterns: patterns without `..`, and for unions

r[patterns.struct.constraint-struct]
If `..` is not used, a struct pattern used to match a struct is required to specify all fields:

```rust
# struct Struct {
#    a: i32,
#    b: char,
#    c: bool,
# }
# let mut struct_value = Struct{a: 10, b: 'X', c: false};
#
match struct_value {
    Struct{a: 10, b: 'X', c: false} => (),
    Struct{a: 10, b: 'X', ref c} => (),
    Struct{a: 10, b: 'X', ref mut c} => (),
    Struct{a: 10, b: 'X', c: _} => (),
    Struct{a: _, b: _, c: _} => (),
}
```

r[patterns.struct.constraint-union]
A struct pattern used to match a union must specify exactly one field (see [Pattern matching on unions](../items/unions/pattern-matching-on-unions.md#pattern-matching-on-unions)).

r[patterns.struct.binding-shorthand]
The [IDENTIFIER](../lexical-structure/identifiers.md) syntax matches any value and binds it to a variable with the same name as the given field. It is a shorthand for `fieldname: fieldname`. The `ref` and `mut` qualifiers can be included with the behavior as described in [patterns.ident.ref](identifier-pattern-bindings-and-subpatterns.md).

```rust
# struct Struct {
#    a: i32,
#    b: char,
#    c: bool,
# }
# let struct_value = Struct{a: 10, b: 'X', c: false};
#
let Struct { a, b, c } = struct_value;
```

r[patterns.struct.refutable]
A struct pattern is refutable if the [PathInExpression](../names/paths/paths-in-expressions.md) resolves to a constructor of an enum with more than one variant, or one of its subpatterns is refutable.

r[patterns.struct.namespace]
A struct pattern matches against the struct, union, or enum variant whose constructor is resolved from [PathInExpression](../names/paths/paths-in-expressions.md) in the [type namespace](../names/namespaces.md). See [patterns.tuple-struct.namespace](tuple-struct-patterns.md) for more details.

Source: [`patterns`](https://doc.rust-lang.org/1.100.1/reference/patterns.html#struct-patterns).
