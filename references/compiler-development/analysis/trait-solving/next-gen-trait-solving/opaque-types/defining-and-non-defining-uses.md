# New solver: defining and non-defining uses, anywhere in the scope

## Opaque types in the new solver

The way [opaque types](../../../opaque-types/type-alias-impl-trait.md) are handled in the new solver differs from the old implementation.
This should be a self-contained explanation of the behavior in the new solver.

## Non-Defining vs Defining Uses

The distinction between non-defining and defining uses determines the inference behavior and governs the strictness of the abstraction. A defining use reveals the underlying hidden type, while a non-defining use enforces rigidity, treating the type as an abstract placeholder.

### Non-defining Use

This concept is what makes an opaque type rigid. By treating the underlying type as unknown, the solver maintains abstraction.

```rust
fn foo() -> impl Copy {
    let x: u32 = 56;
    x 
}

fn bar() {
    let x = foo();
    // Even though we know 'foo' returns a u32.The solver enforces 
    // rigidity here and is a NON-DEFINING use.
}
```

### Defining Use

This is where the opaque type is actually defined. A defining use tells the compiler exactly what the concrete type is behind the abstraction.

```rust
fn foo() -> impl Copy {
    let x: u32 = 56;
    // The return value x defines the hidden type as u32 and is a DEFINING use.
    x
}
```

## opaque types can be defined anywhere

Opaque types in their defining-scope can be defined anywhere, whether when simply relating types
or in the trait solver. This removes order dependence and incompleteness. Without this the result
of a goal can differ due to subtle reasons, e.g. whether we try to evaluate a goal using the
opaque before the first defining use of the opaque.

Source: [`opaque-types`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/solve/opaque-types.md).
