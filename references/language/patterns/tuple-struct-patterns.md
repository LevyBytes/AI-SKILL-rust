# Tuple struct patterns

r[patterns.tuple-struct]

r[patterns.tuple-struct.syntax]

```grammar,patterns
TupleStructPattern -> PathInExpression `(` TupleStructItems? `)`

TupleStructItems -> Pattern ( `,` Pattern )* `,`?
```

r[patterns.tuple-struct.intro]
Tuple struct patterns match tuple struct and enum values that match all criteria defined by its subpatterns. They are also used to [destructure](destructuring.md) a tuple struct or enum value.

r[patterns.tuple-struct.refutable]
A tuple struct pattern is refutable if the [PathInExpression](../names/paths/paths-in-expressions.md) resolves to a constructor of an enum with more than one variant, or one of its subpatterns is refutable.

r[patterns.tuple-struct.namespace]
A tuple struct pattern matches against the tuple struct or [tuple-like enum variant](../items/enumerations/field-less-enums-and-unit-only-enums.md) whose constructor is resolved from [PathInExpression](../names/paths/paths-in-expressions.md) in the [value namespace](../names/namespaces.md).

> [!NOTE]
> Conversely, a struct pattern for a tuple struct or [tuple-like enum variant](../items/enumerations/field-less-enums-and-unit-only-enums.md), e.g. `S { 0: _ }`, matches against the tuple struct or variant whose constructor is resolved in the [type namespace](../names/namespaces.md).
>
> ```rust,no_run
> enum E1 { V(u16) }
> enum E2 { V(u32) }
>
> // Import `E1::V` from the type namespace only.
> mod _0 {
>     const V: () = (); // For namespace masking.
>     pub(super) use super::E1::*;
> }
> use _0::*;
>
> // Import `E2::V` from the value namespace only.
> mod _1 {
>     struct V {} // For namespace masking.
>     pub(super) use super::E2::*;
> }
> use _1::*;
>
> fn f() {
>     // This struct pattern matches against the tuple-like
>     // enum variant whose constructor was found in the type
>     // namespace.
>     let V { 0: ..=u16::MAX } = (loop {}) else { loop {} };
>     // This tuple struct pattern matches against the tuple-like
>     // enum variant whose constructor was found in the value
>     // namespace.
>     let V(..=u32::MAX) = (loop {}) else { loop {} };
> }
> # // Required due to the odd behavior of `super` within functions.
> # fn main() {}
> ```
>
> The Lang team has made certain decisions, such as in [PR #138458](https://github.com/rust-lang/rust/pull/138458), that raise questions about the desirability of using the value namespace in this way for patterns, as described in [PR #140593](https://github.com/rust-lang/rust/pull/140593#issuecomment-2972338457). It might be prudent to not intentionally rely on this nuance in your code.

Source: [`patterns`](https://doc.rust-lang.org/1.100.1/reference/patterns.html#tuple-struct-patterns).
