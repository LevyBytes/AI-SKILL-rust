# `ControlFlow`, `Try` and the `?` operator

- Open when a closure or visitor tells its caller to continue or to break with a value. [`std::ops::ControlFlow` enum, with its methods](control-flow-enum/INDEX.md).
- Open when generic code uses `?` on any fallible type, or a custom type should support it. [`std::ops::Try` trait, with its methods](try-trait/INDEX.md).
- Open when `?` reports that a failure cannot be converted to the function's return type, or a custom type must accept one. [`std::ops::FromResidual` trait](from-residual-trait.md).
- Open when a success type and a failure part should be put back together into `Option` or `Result` in generic code. [`std::ops::Residual` trait](residual-trait.md).
- Open when working with `Yeet`: implement `FromResidual<Yeet<T>>` on your type to enable `do yeet expr` syntax in functions returning your type. [`std::ops::Yeet` struct](yeet-struct.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
