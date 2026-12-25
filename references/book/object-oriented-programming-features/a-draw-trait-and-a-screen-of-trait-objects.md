# Defining a Trait for Common Behavior: a `Draw` trait and a `Screen` of trait objects

To implement the behavior that we want `gui` to have, we’ll define a trait
named `Draw` that will have one method named `draw`. Then, we can define a
vector that takes a trait object. A _trait object_ points to both an instance
of a type implementing our specified trait and a table used to look up trait
methods on that type at runtime. We create a trait object by specifying some
sort of pointer, such as a reference or a `Box<T>` smart pointer, then the
`dyn` keyword, and then specifying the relevant trait. (We’ll talk about the
reason trait objects must use a pointer in [“Dynamically Sized Types and the
`Sized` Trait”](../advanced-features/advanced-types/dynamically-sized-types-and-the-sized-trait.md#dynamically-sized-types-and-the-sized-trait) in Chapter 20.) We can use
trait objects in place of a generic or concrete type. Wherever we use a trait
object, Rust’s type system will ensure at compile time that any value used in
that context will implement the trait object’s trait. Consequently, we don’t
need to know all the possible types at compile time.

We’ve mentioned that, in Rust, we refrain from calling structs and enums
“objects” to distinguish them from other languages’ objects. In a struct or
enum, the data in the struct fields and the behavior in `impl` blocks are
separated, whereas in other languages, the data and behavior combined into one
concept is often labeled an object. Trait objects differ from objects in other
languages in that we can’t add data to a trait object. Trait objects aren’t as
generally useful as objects in other languages: Their specific purpose is to
allow abstraction across common behavior.

Listing 18-3 shows how to define a trait named `Draw` with one method named
`draw`.

Filename: src/lib.rs

```rust,noplayground
pub trait Draw {
    fn draw(&self);
}
```

Listing 18-3: Definition of the `Draw` trait

This syntax should look familiar from our discussions on how to define traits
in Chapter 10. Next comes some new syntax: Listing 18-4 defines a struct named
`Screen` that holds a vector named `components`. This vector is of type
`Box<dyn Draw>`, which is a trait object; it’s a stand-in for any type inside a
`Box` that implements the `Draw` trait.

Filename: src/lib.rs

```rust,noplayground
# pub trait Draw {
#     fn draw(&self);
# }
#
pub struct Screen {
    pub components: Vec<Box<dyn Draw>>,
}
```

Listing 18-4: Definition of the `Screen` struct with a `components` field holding a vector of trait objects that implement the `Draw` trait

On the `Screen` struct, we’ll define a method named `run` that will call the
`draw` method on each of its `components`, as shown in Listing 18-5.

Source: [`ch18-02`](https://doc.rust-lang.org/1.100.1/book/ch18-02-trait-objects.html#defining-a-trait-for-common-behavior).
