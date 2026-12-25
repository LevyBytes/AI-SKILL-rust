# Typestate Programming with a builder

The concept of [typestates](https://en.wikipedia.org/wiki/Typestate_analysis) describes the encoding of information about the current state of an object into the type of that object. Although this can sound a little arcane, if you have used the [Builder Pattern](https://doc.rust-lang.org/1.0.0/style/ownership/builders.html) in Rust, you have already started using Typestate Programming!

The full example is in [typestate-programming-example.rs](../../../assets/embedded/typestate-programming-example.rs), 41 lines.

In this example, there is no direct way to create a `Foo` object. We must create a `FooBuilder`, and properly initialize it before we can obtain the `Foo` object we want.

This minimal example encodes two states:

* `FooBuilder`, which represents an "unconfigured", or "configuration in process" state
* `Foo`, which represents a "configured", or "ready to use" state.

## Strong Types

Because Rust has a [Strong Type System](https://en.wikipedia.org/wiki/Strong_and_weak_typing), there is no easy way to magically create an instance of `Foo`, or to turn a `FooBuilder` into a `Foo` without calling the `into_foo()` method. Additionally, calling the `into_foo()` method consumes the original `FooBuilder` structure, meaning it can not be reused without the creation of a new instance.

This allows us to represent the states of our system as types, and to include the necessary actions for state transitions into the methods that exchange one type for another. By creating a `FooBuilder`, and exchanging it for a `Foo` object, we have walked through the steps of a basic state machine.

Source: [`typestate-programming`](https://doc.rust-lang.org/1.100.1/embedded-book/static-guarantees/typestate-programming.html). CC BY-SA 4.0, split and reformatted.
