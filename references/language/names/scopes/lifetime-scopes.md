# Lifetime scopes, including `for<'a>` and `impl Trait`

r[names.scopes.lifetimes]

r[names.scopes.lifetimes.intro]
Lifetime parameters are declared in a [GenericParams](../../items/generic-parameters/generic-parameters.md) list and [higher-ranked trait bounds](../../type-system/trait-and-lifetime-bounds/higher-ranked-trait-bounds.md).

r[names.scopes.lifetimes.special]
The `'static` lifetime and [placeholder lifetime](../../type-system/lifetime-elision/lifetime-elision-in-functions.md) `'_` have a special meaning and cannot be declared as a parameter.

## Lifetime generic parameter scopes

r[names.scopes.lifetimes.generic]
[Constant](../../items/constant-items/constant-items.md) and [static](../../items/static-items/static-items.md) items and [const contexts](../../constant-evaluation/const-context.md) only ever allow `'static` lifetime references, so no other lifetime may be in scope within them. [Associated consts](../../items/associated-items/associated-constants.md#associated-constants) do allow referring to lifetimes declared in their trait or implementation.

## Higher-ranked trait bound scopes

r[names.scopes.lifetimes.higher-ranked]
The scope of a lifetime parameter declared as a [higher-ranked trait bound](../../type-system/trait-and-lifetime-bounds/higher-ranked-trait-bounds.md) depends on the scenario where it is used.

* As a [TypeBoundWhereClauseItem](../../items/generic-parameters/where-clauses.md) the declared lifetimes are in scope in the type and the type bounds.
* As a [TraitBound](../../type-system/trait-and-lifetime-bounds/where-trait-and-lifetime-bounds-are-written.md) the declared lifetimes are in scope within the bound type path.
* As a [BareFunctionType](../../type-system/types/function-pointer-types.md) the declared lifetimes are in scope within the function parameters and return type.

```rust
# trait Trait<'a>{}

fn where_clause<T>()
    // 'a is in scope in both the type and the type bounds.
    where for <'a> &'a T: Trait<'a>
{}

fn bound<T>()
    // 'a is in scope within the bound.
    where T: for <'a> Trait<'a>
{}

# struct Example<'a> {
#     field: &'a u32
# }

// 'a is in scope in both the parameters and return type.
type FnExample = for<'a> fn(x: Example<'a>) -> Example<'a>;
```

## Impl trait restrictions

r[names.scopes.lifetimes.impl-trait]
[Impl trait](../../type-system/types/impl-trait-type/syntax-and-limitations.md) types can only reference lifetimes declared on a function or implementation.

```rust
# trait Trait1 {
#     type Item;
# }
# trait Trait2<'a> {}
#
# struct Example;
#
# impl Trait1 for Example {
#     type Item = Element;
# }
#
# struct Element;
# impl<'a> Trait2<'a> for Element {}
#
// The `impl Trait2` here is not allowed to refer to 'b but it is allowed to
// refer to 'a.
fn foo<'a>() -> impl for<'b> Trait1<Item = impl Trait2<'a> + use<'a>> {
    // ...
#    Example
}
```

Source: [`scopes`](https://doc.rust-lang.org/1.100.1/reference/names/scopes.html#lifetime-scopes).
