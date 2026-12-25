# Ambiguities: glob imports against outer names

r[names.resolution.expansion.imports.ambiguity.glob-vs-outer]
Names in imports and macro invocations may not be resolved through glob imports when there is another candidate available in an [outer scope](stages-of-name-resolution.md).

r[names.resolution.expansion.imports.ambiguity.panic-hack]

> [!NOTE]
> When one of [`core::panic!`](../../../core/macros/panic-macro-and-examples.md) or [`std::panic!`](../../../std/macros/panic-macro.md) is brought into scope due to the [standard library prelude](../preludes/standard-library-prelude.md), and a user-written [glob import](../../items/use-declarations/glob-imports.md) brings the other into scope, `rustc` currently allows use of `panic!`, even though it is ambiguous. The user-written glob import takes precedence to resolve this ambiguity.
>
> In Rust 2021 and later, [`core::panic!`](../../../core/macros/panic-macro-and-examples.md) and [`std::panic!`](../../../std/macros/panic-macro.md) operate identically. But in earlier editions, they differ; only [`std::panic!`](../../../std/macros/panic-macro.md) accepts a [`String`](../../../alloc/string/string-struct/string-struct.md) as the format argument.
>
> E.g., this is an error:
>
> ```rust,edition2018,compile_fail,E0308
> extern crate core;
> use ::core::prelude::v1::*;
> fn main() {
>     panic!(std::string::String::new()); // ERROR.
> }
> ```
>
> And this is accepted:
>
> 
> ```rust,edition2018,ignore
> #![no_std]
> extern crate std;
> use ::std::prelude::v1::*;
> fn main() {
>     panic!(std::string::String::new()); // OK.
> }
> ```
>
> Don't rely on this behavior; the plan is to remove it.
>
> For details, see [Rust issue #147319](https://github.com/rust-lang/rust/issues/147319).

```rust,compile_fail,E0659
mod glob {
    pub mod ambig {
        pub struct Name;
    }
}

// Outer `ambig` candidate.
pub mod ambig {
    pub struct Name;
}

const _: () = {
    // Cannot resolve `ambig` through this glob
    // because of the outer `ambig` candidate above.
    use glob::*;
    use ambig::Name; // ERROR: `ambig` is ambiguous.
};
```

```rust,compile_fail,E0659
// As above, but with macros.
pub mod m {
    macro_rules! f {
        () => {};
    }
    pub(crate) use f;
}
pub mod glob {
    macro_rules! f {
        () => {};
    }
    pub(crate) use f as ambig;
}

use m::f as ambig;

const _: () = {
    use glob::*;
    ambig!(); // ERROR: `ambig` is ambiguous.
};
```

Source: [`name-resolution`](https://doc.rust-lang.org/1.100.1/reference/names/name-resolution.html#ambiguities).
