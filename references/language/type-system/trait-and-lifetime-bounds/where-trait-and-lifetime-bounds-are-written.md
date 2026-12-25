# Where trait and lifetime bounds are written, `?Sized` and use bounds

## Trait and lifetime bounds

r[bound]

r[bound.syntax]

```grammar,miscellaneous
Bounds -> Bound ( `+` Bound )* `+`?

Bound -> Lifetime | TraitBound | UseBound

TraitBound ->
      ( `?` | ForLifetimes )? TypePath
    | `(` ( `?` | ForLifetimes )? TypePath `)`

LifetimeBounds -> ( Lifetime `+` )* Lifetime?

Lifetime ->
      LIFETIME_OR_LABEL
    | `'static`
    | `'_`

UseBound -> `use` UseBoundGenericArgs

UseBoundGenericArgs ->
      `<` `>`
    | `<` ( UseBoundGenericArg `,`)* UseBoundGenericArg `,`? `>`

UseBoundGenericArg ->
      Lifetime
    | IDENTIFIER
    | `Self`
```

r[bound.intro]
[Trait](../../items/traits/traits.md#trait-bounds) and lifetime bounds provide a way for [generic items](../../items/generic-parameters/generic-parameters.md) to restrict which types and lifetimes are used as their parameters. Bounds can be provided on any type in a [where clause](../../items/generic-parameters/where-clauses.md#where-clauses). There are also shorter forms for certain common cases:

* Bounds written after declaring a [generic parameter](../../items/generic-parameters/generic-parameters.md): `fn f<A: Copy>() {}` is the same as `fn f<A>() where A: Copy {}`.
* In trait declarations as [supertraits](../../items/traits/supertraits.md#supertraits): `trait Circle : Shape {}` is equivalent to `trait Circle where Self : Shape {}`.
* In trait declarations as bounds on [associated types](../../items/associated-items/associated-type-declarations-and-definitions.md): `trait A { type B: Copy; }` is equivalent to `trait A where Self::B: Copy { type B; }`.

r[bound.satisfaction]
Bounds on an item must be satisfied when using the item. When type checking and borrow checking a generic item, the bounds can be used to determine that a trait is implemented for a type. For example, given `Ty: Trait`

* In the body of a generic function, methods from `Trait` can be called on `Ty` values. Likewise associated constants on the `Trait` can be used.
* Associated types from `Trait` can be used.
* Generic functions and types with a `T: Trait` bounds can be used with `Ty` being used for `T`.

```rust
# type Surface = i32;
trait Shape {
    fn draw(&self, surface: Surface);
    fn name() -> &'static str;
}

fn draw_twice<T: Shape>(surface: Surface, sh: T) {
    sh.draw(surface);           // Can call method because T: Shape
    sh.draw(surface);
}

fn copy_and_draw_twice<T: Copy>(surface: Surface, sh: T) where T: Shape {
    let shape_copy = sh;        // doesn't move sh because T: Copy
    draw_twice(surface, sh);    // Can use generic function because T: Shape
}

struct Figure<S: Shape>(S, S);

fn name_figure<U: Shape>(
    figure: Figure<U>,          // Type Figure<U> is well-formed because U: Shape
) {
    println!(
        "Figure of two {}",
        U::name(),              // Can use associated function
    );
}
```

## `?Sized`

r[bound.sized]

`?` is only used to relax the implicit [`Sized`](../../../core/marker/sized-meta-sized-and-pointee-sized-traits.md) trait bound for [type parameters](../types/type-parameters.md) or [associated types](../../items/associated-items/associated-type-declarations-and-definitions.md). `?Sized` may not be used as a bound for other types.

## Use bounds

r[bound.use]

Certain bounds lists may include a `use<..>` bound to control which generic parameters are captured by the `impl Trait` [abstract return type](../types/impl-trait-type/abstract-return-types.md#abstract-return-types).  See [precise capturing](../types/impl-trait-type/capturing-generic-parameters.md#precise-capturing) for more details.

Source: [`trait-bounds`](https://doc.rust-lang.org/1.100.1/reference/trait-bounds.html).
