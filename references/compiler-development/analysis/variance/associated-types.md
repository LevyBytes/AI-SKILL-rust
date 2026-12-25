# Variance and associated types

Traits with associated types – or at minimum projection
expressions – must be invariant with respect to all of their inputs.
To see why this makes sense, consider what subtyping for a trait reference means:

```text
<T as Trait> <: <U as Trait>
```

It means that if I know that `T as Trait`, I also know that `U as Trait`.
Moreover, if you think of it as dictionary passing style,
it means that a dictionary for `<T as Trait>` is safe to use where
a dictionary for `<U as Trait>` is expected.

The problem is that when you can project types out from `<T as Trait>`, the relationship to types projected out of `<U as Trait>`
is completely unknown unless `T==U` (see #21726 for more details).
Making `Trait` invariant ensures that this is true.

Another related reason is that if we didn't make traits with
associated types invariant, then projection is no longer a function with a single result.
Consider:

```rust,ignore
trait Identity { type Out; fn foo(&self); }
impl<T> Identity for T { type Out = T; ... }
```

Now if I have `<&'static () as Identity>::Out`, this can be
validly derived as `&'a ()` for any `'a`:

```text
<&'a () as Identity> <: <&'static () as Identity>
if &'static () < : &'a ()   -- Identity is contravariant in Self
if 'static : 'a             -- Subtyping rules for relations
```

This change otoh means that `<'static () as Identity>::Out` is
always `&'static ()` (which might then be upcast to `'a ()`,
separately).
This was helpful in solving #21750.

Source: [`variance`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/variance.md#variance-and-associated-types).
