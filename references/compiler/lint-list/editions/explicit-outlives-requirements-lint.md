# `explicit_outlives_requirements` lint (allowed by default)

The `explicit_outlives_requirements` lint detects unnecessary
lifetime bounds that can be inferred.

## Example

```rust,compile_fail
# #![allow(unused)]
#![deny(explicit_outlives_requirements)]
#![deny(warnings)]

struct SharedRef<'a, T>
where
    T: 'a,
{
    data: &'a T,
}
```

This will produce:

```text
error: outlives requirements can be inferred
 --> lint_example.rs:6:24
  |
6 |   struct SharedRef<'a, T>
  |  ________________________^
7 | | where
8 | |     T: 'a,
  | |__________^ help: remove this bound
  |
note: the lint level is defined here
 --> lint_example.rs:2:9
  |
2 | #![deny(explicit_outlives_requirements)]
  |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

## Explanation

If a struct, enum or union contains a reference, such as `&'a T`,
the compiler requires that `T` outlives the lifetime `'a`.
This historically required writing an explicit lifetime bound to indicate this requirement.
However, this can be overly explicit, causing clutter and unnecessary complexity.
The language was changed to automatically infer some classes of lifetime bounds
if they are not specified.
Specifically, if a struct, enum or union contains a reference, directly or indirectly,
to `T` with lifetime `'x` and `'x` refers to a lifetime parameter,
then it will infer that `T: 'x` is a requirement.

See [RFC 2093](https://rust-lang.github.io/rfcs/2093-infer-outlives.html) for more details.

> [!NOTE]
> This lint intentionally doesn't get emitted for explicit outlives-bounds on type
> parameters that aren't bounded by `Sized` (unless they're higher-ranked) since unlike
> implicit outlives-bounds these may affect the implicit lifetime bound of trait object
> types that are passed as arguments to the overarching struct, enum or union.
>
> Rephrased, they participate in [trait object lifetime defaulting](../../../language/type-system/lifetime-elision/default-trait-object-lifetimes.md#default-trait-object-lifetimes).
>
> Consider the following piece of code where removing bound `T: 'a` would lead to a lifetime
> error in function `scope`:
>
> ```rust,no_run
> struct Ref<'a, T: ?Sized + 'a>(&'a T);
>
> fn scope() {
>     let buf = String::new();
>     let str = buf.as_str();
>     render(Ref(&str));
> }
>
> fn render(_: Ref<dyn std::fmt::Display>) {}
> ```
>
> Due to the explicit outlives-bound the function `render` above is equivalent to:
>
> ```rust,ignore (incomplete)
> fn render<'r>(_: Ref<'r, dyn std::fmt::Display + 'r>) {}
> ```
>
> If it wasn't for that explicit bound then the function would mean the following instead:
>
> ```rust,ignore (incomplete)
> fn render<'r>(_: Ref<'r, dyn std::fmt::Display + 'static>) {}
> ```

Source: [`allowed-by-default`](https://doc.rust-lang.org/1.100.1/rustc/lints/listing/allowed-by-default.html#explicit-outlives-requirements).
