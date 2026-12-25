# Main functions: allowed signatures, `Termination` and the `no_main` attribute

r[crate.main]

r[crate.main.executable]
A crate that contains a `main` [function](items/functions/functions.md) can be compiled to an executable.

r[crate.main.restriction]
If a `main` function is present, it must take no arguments, must not declare any [trait or lifetime bounds](type-system/trait-and-lifetime-bounds/where-trait-and-lifetime-bounds-are-written.md), must not have any [where clauses](items/generic-parameters/where-clauses.md#where-clauses), and its return type must implement the [`Termination`](../std/process/termination-trait.md) trait.

```rust
fn main() {}
```

```rust
fn main() -> ! {
    std::process::exit(0);
}
```

```rust
fn main() -> impl std::process::Termination {
    std::process::ExitCode::SUCCESS
}
```

r[crate.main.import]
The `main` function may be an import, e.g. from an external crate or from the current one.

```rust
mod foo {
    pub fn bar() {
        println!("Hello, world!");
    }
}
use foo::bar as main;
```

> [!NOTE]
> Types with implementations of [`Termination`](../std/process/termination-trait.md) in the standard library include:
>
> * `()`
> * [`!`](type-system/types/never-type.md)
> * [`Infallible`](../core/convert/infallible-alias.md)
> * [`ExitCode`](../std/process/exit-code-struct/exit-code-struct.md)
> * `Result<T, E> where T: Termination, E: Debug`

## Uncaught foreign unwinding

r[crate.uncaught-foreign-unwinding]

When a "foreign" unwind (e.g. an exception thrown from C++ code, or a `panic!` in Rust code using a different panic handler) propagates beyond the `main` function, the process will be safely terminated. This may take the form of an abort, in which case it is not guaranteed that any `Drop` calls will be executed, and the error output may be less informative than if the runtime had been terminated by a "native" Rust `panic`.

For more information, see the [panic documentation](panic/unwinding-across-ffi-boundaries.md#unwinding-across-ffi-boundaries).

## The `no_main` attribute

r[crate.no_main]

The *`no_main` [attribute](attributes/attributes.md)* may be applied at the crate level to disable emitting the `main` symbol for an executable binary. This is useful when some other object being linked to defines `main`.

Source: [`crates-and-source-files`](https://doc.rust-lang.org/1.100.1/reference/crates-and-source-files.html#main-functions).
