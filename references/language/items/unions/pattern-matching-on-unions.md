# Pattern matching on unions

r[items.union.pattern]

r[items.union.pattern.intro]
Another way to access union fields is to use pattern matching.

r[items.union.pattern.one-field]
Pattern matching on union fields uses the same syntax as struct patterns, except that the pattern must specify exactly one field.

r[items.union.pattern.safety]
Since pattern matching is like reading the union with a particular field, it has to be placed in `unsafe` blocks as well.

```rust
# union MyUnion { f1: u32, f2: f32 }
#
fn f(u: MyUnion) {
    unsafe {
        match u {
            MyUnion { f1: 10 } => { println!("ten"); }
            MyUnion { f2 } => { println!("{}", f2); }
        }
    }
}
```

> [!WARNING]
> The order in which the subpatterns of a pattern are tested is not specified. A union field named in a pattern may be read even when the pattern as a whole does not match. Reading a union field is undefined behavior unless it holds a valid value of its type (see [items.union.fields.validity](initializing-reading-and-writing-fields.md)). Nothing else in the pattern can be relied on to prevent the read.
>
> In particular, when implementing a C-style tagged union, avoid matching the tag and the corresponding union field within a single pattern: the union field may be read even when the tag does not match.
>
> To read a union field only when a condition holds, test the condition and read the field in separate steps whose evaluation order is specified. For a C tagged union, match on the tag first and read the union field within the matched arm:
>
> ```rust
> #[repr(u32)]
> enum Tag { I, F }
>
> #[repr(C)]
> union U {
>     i: i32,
>     f: f32,
> }
>
> #[repr(C)]
> struct Value {
>     tag: Tag,
>     u: U,
> }
>
> fn is_zero(v: Value) -> bool {
>     match v.tag {
>         Tag::I => unsafe { v.u.i == 0 },
>         Tag::F => unsafe { v.u.f == 0.0 },
>     }
> }
> ```

Source: [`unions`](https://doc.rust-lang.org/1.100.1/reference/items/unions.html#pattern-matching-on-unions).
