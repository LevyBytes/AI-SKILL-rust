# The `type_length_limit` attribute

r[attributes.limits.type_length_limit]

r[attributes.limits.type_length_limit.intro]
The *`type_length_limit` [attribute](attributes.md)* sets the maximum number of type substitutions allowed when constructing a concrete type during monomorphization.

> [!NOTE]
> `rustc` only enforces the limit when the nightly `-Zenforce-type-length-limit` flag is active.
>
> For more information, see [Rust PR #127670](https://github.com/rust-lang/rust/pull/127670).

> [!EXAMPLE]
> 
> ```rust,ignore
> #![type_length_limit = "4"]
>
> fn f<T>(x: T) {}
>
> // This fails to compile because monomorphizing to
> // `f::<((((i32,), i32), i32), i32)>` requires more
> // than 4 type elements.
> f(((((1,), 2), 3), 4));
> ```

> [!NOTE]
> The default value in `rustc` is `1048576`.

r[attributes.limits.type_length_limit.syntax]
The `type_length_limit` attribute uses the [MetaNameValueStr](meta-item-attribute-syntax.md) syntax. The value in the string must be a non-negative number.

r[attributes.limits.type_length_limit.allowed-positions]
The `type_length_limit` attribute may only be applied to the crate root.

> [!NOTE]
> `rustc` ignores use in other positions but lints against it. This may become an error in the future.

r[attributes.limits.type_length_limit.duplicates]
Only the first use of `type_length_limit` on an item has effect.

> [!NOTE]
> `rustc` lints against any use following the first. This may become an error in the future.

Source: [`limits`](https://doc.rust-lang.org/1.100.1/reference/attributes/limits.html#the-type_length_limit-attribute).
