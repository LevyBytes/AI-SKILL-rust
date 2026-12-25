# Recursive types

r[type.recursive]

r[type.recursive.intro]
Nominal types - [structs](struct-types.md), [enumerations](enumerated-types.md), and [unions](union-types.md) - may be recursive. That is, each `enum` variant or `struct` or `union` field may refer, directly or indirectly, to the enclosing `enum` or `struct` type itself.

r[type.recursive.constraint]
Such recursion has restrictions:

* Recursive types must include a nominal type in the recursion (not mere [type aliases](../../items/type-aliases.md), or other structural types such as [arrays](array-types.md) or [tuples](tuple-types.md)). So `type Rec = &'static [Rec]` is not allowed.
* The size of a recursive type must be finite; in other words the recursive fields of the type must be [pointer types](pointer-types.md).

An example of a *recursive* type and its use:

```rust
enum List<T> {
    Nil,
    Cons(T, Box<List<T>>)
}

let a: List<i32> = List::Cons(7, Box::new(List::Cons(13, Box::new(List::Nil))));
```

Source: [`types`](https://doc.rust-lang.org/1.100.1/reference/types.html#recursive-types).
