# Visibility of items and struct fields, and paths with `super` and `self`

## Visibility

By default, the items in a module have private visibility, but this can be
overridden with the `pub` modifier. Only the public items of a module can be
accessed from outside the module scope.

The full example is in [visibility-of-items-structs-super-and-self-example.rs](../../../assets/by-example/visibility-of-items-structs-super-and-self-example.rs), 120 lines. It is marked `editable` upstream.

## Struct visibility

Structs have an extra level of visibility with their fields. The visibility
defaults to private, and can be overridden with the `pub` modifier. This
visibility only matters when a struct is accessed from outside the module
where it is defined, and has the goal of hiding information (encapsulation).

The full example is in [visibility-of-items-structs-super-and-self-example-two.rs](../../../assets/by-example/visibility-of-items-structs-super-and-self-example-two.rs), 42 lines. It is marked `editable` upstream.

### See also:

[generics](../generics/generics.md) and [methods](../functions/associated-functions-and-methods.md)

## `super` and `self`

The `super` and `self` keywords can be used in the path to remove ambiguity
when accessing items and to prevent unnecessary hardcoding of paths.

The full example is in [visibility-of-items-structs-super-and-self-example-three.rs](../../../assets/by-example/visibility-of-items-structs-super-and-self-example-three.rs), 49 lines. It is marked `editable` upstream.

Source: [`visibility`](https://doc.rust-lang.org/1.100.1/rust-by-example/mod/visibility.html), [`struct_visibility`](https://doc.rust-lang.org/1.100.1/rust-by-example/mod/struct_visibility.html), [`super`](https://doc.rust-lang.org/1.100.1/rust-by-example/mod/super.html).
