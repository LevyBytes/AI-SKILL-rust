# The `#[test]` attribute: generated re-exports

Many Rust programmers rely on a built-in attribute called `#[test]`.
All you have to do is mark a function and include some asserts like so:

```rust,ignore
#[test]
fn my_test() {
    assert!(2+2 == 4);
}
```

When this program is compiled using `rustc --test` or `cargo test`, it will
produce an executable that can run this, and any other test function.
This method of testing allows tests to live alongside code in an organic way.
You can even put tests inside private modules:

```rust,ignore
mod my_priv_mod {
    fn my_priv_func() -> bool {}

    #[test]
    fn test_priv_func() {
        assert!(my_priv_func());
    }
}
```

Private items can thus be easily tested without worrying about how to expose
them to any sort of external testing apparatus.
This is key to the ergonomics of testing in Rust.
Semantically, however, it's rather odd.
How does any sort of `main` function invoke these tests if they're not visible?
What exactly is `rustc --test` doing?

`#[test]` is implemented as a syntactic transformation inside the compiler's
[`rustc_ast`](https://github.com/rust-lang/rust/tree/HEAD/compiler/rustc_ast).
Essentially, it's a fancy [`macro`](macro-expansion/code-and-data-structures.md) that rewrites the crate in 3 steps:

## Step 1: Re-Exporting

As mentioned earlier, tests can exist inside private modules, so we need a
way of exposing them to the main function, without breaking any existing code.
To that end, [`rustc_ast`](https://github.com/rust-lang/rust/tree/HEAD/compiler/rustc_ast) will create local modules called
`__test_reexports` that recursively reexport tests.
This expansion translates the above example into:

```rust,ignore
mod my_priv_mod {
    fn my_priv_func() -> bool {}

    pub fn test_priv_func() {
        assert!(my_priv_func());
    }

    pub mod __test_reexports {
        pub use super::test_priv_func;
    }
}
```

Now, our test can be accessed as `my_priv_mod::__test_reexports::test_priv_func`.
For deeper module structures, `__test_reexports` will reexport modules that contain tests, so a
test at `a::b::my_test` becomes `a::__test_reexports::b::__test_reexports::my_test`.
While this process seems pretty safe,
what happens if there is an existing `__test_reexports` module?
The answer: nothing.

To explain, we need to understand how Rust's [Abstract Syntax Tree](ast-validation.md)
represents [identifiers](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/symbol/struct.Ident.html).
The name of every function, variable, module, etc. is not stored as a string,
but rather as an opaque [Symbol](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/symbol/struct.Symbol.html) which is essentially an ID number for each identifier.
The compiler keeps a separate hashtable that allows us to recover
the human-readable name of a Symbol when necessary (such as when printing a syntax error).
When the compiler generates the `__test_reexports` module,
it generates a new [Symbol](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/symbol/struct.Symbol.html) for the identifier,
so while the compiler-generated `__test_reexports` may share a name
with your hand-written one, it will not share a [Symbol](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/symbol/struct.Symbol.html).
This technique prevents name collision during code generation and is the foundation
of Rust's [`macro`](macro-expansion/code-and-data-structures.md) hygiene.

Source: [`test-implementation`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/test-implementation.md).
