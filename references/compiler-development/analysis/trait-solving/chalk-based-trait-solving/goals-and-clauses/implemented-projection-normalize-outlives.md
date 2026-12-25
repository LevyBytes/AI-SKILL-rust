# Domain goals `Implemented`, `ProjectionEq`, `Normalize` and `Outlives`

## Implemented(TraitRef)

e.g. `Implemented(i32: Copy)`

True if the given trait is implemented for the given input types and lifetimes.

## ProjectionEq(Projection = Type)

e.g. `ProjectionEq<T as Iterator>::Item = u8`

The given associated type `Projection` is equal to `Type`; this can be proved
with either normalization or using placeholder associated types. See
[the section on associated types in Chalk Book](https://rust-lang.github.io/chalk/book/clauses/type_equality.html).

## Normalize(Projection -> Type)

e.g. `ProjectionEq<T as Iterator>::Item -> u8`

The given associated type `Projection` can be [normalized](https://rust-lang.github.io/chalk/book/clauses/type_equality.html#normalize) to `Type`.

As discussed in [the section on associated
types in Chalk Book](https://rust-lang.github.io/chalk/book/clauses/type_equality.html), `Normalize` implies `ProjectionEq`,
but not vice versa. In general, proving `Normalize(<T as Trait>::Item -> U)`
also requires proving `Implemented(T: Trait)`.

## Outlives(Type: Region), Outlives(Region: Region)

e.g. `Outlives(&'a str: 'b)`, `Outlives('a: 'static)`

True if the given type or region on the left outlives the right-hand region.

Source: [`goals-and-clauses`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/traits/goals-and-clauses.md#implementedtraitref).
