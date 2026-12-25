# Associated items

- Open when asking which kinds of items a trait or `impl` block can hold, or what a definition without a body means. [Associated items: declarations in traits and definitions in implementations](associated-items.md).
- Open when declaring a function such as `new` on a type or trait and calling it through a path. [Associated functions and methods](associated-functions-and-methods.md).
- Open when choosing a receiver such as `&self`, `self: Box<Self>` or `self: Pin<&mut Self>`. [Methods and the type of `self`](methods-and-the-type-of-self.md).
- Open when a method takes `mut self`, is called through a trait in scope, or carries attributes on its arguments. [Mutable `self`, trait methods and attributes on method parameters](mutable-self-and-trait-methods.md).
- Open when a trait has `type Item;` and its bounds, generics or definition in an `impl` are in question. [Associated types: declarations and definitions](associated-type-declarations-and-definitions.md).
- Open when a generic associated type such as `type Item<'a>` has conditions before or after its `where`. [Associated types with generics and where clauses, and how `Bounds` relate to `WhereBounds`](associated-types-with-generics-and-bounds.md).
- Open when a short worked trait with an element type and its `Vec` implementation helps. [Associated types container example](associated-types-container-example.md).
- Open when the compiler demands `where Self: 'a` on a lending iterator or a similar trait. [Required where clauses on generic associated types](required-where-clauses-on-gats.md).
- Open when a trait or type defines `const NAME`, has a default value for it, or when evaluation of that value fails. [Associated constants](associated-constants.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
