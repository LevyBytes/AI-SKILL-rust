# Functions

- Open when checking the order of qualifiers in a signature, or what a function without `->` returns. [Functions: declaration syntax, return type and the `const` qualifier](functions.md).
- Open when destructuring an argument in the signature, or when the drop order of arguments and the tail expression matters. [Function parameters and function body](function-parameters-and-body.md).
- Open when a function takes type parameters and the compiler cannot infer them. [Generic functions](generic-functions.md).
- Open when writing `extern "C" fn` so that other languages can call it. [Extern function qualifier: defining functions with an ABI](extern-function-qualifier.md).
- Open when a panic or C++ exception could cross an `extern` function and the choice of `"C"` or `"C-unwind"` decides between abort and unwind. [Extern function qualifier: unwinding across ABI boundaries](unwinding-across-abi-boundaries.md).
- Open when a naked function follows its own calling convention that only assembly code knows. [Extern "custom" functions](extern-custom-functions.md).
- Open when asking which lifetimes an `async fn` captures, or when its arguments are dropped. [Async functions: desugaring and the returned future](async-functions.md).
- Open when defining a Rust function that C callers can pass any number of arguments to, and reading them. [C-variadic functions: the variable argument list](c-variadic-parameter-list.md).
- Open when `next_arg` must read a type that is safe for the value the caller passed. [How a C-variadic definition desugars and `VaList` compatibility](c-variadic-desugaring-and-va-list.md).
- Open when a definition with `...` is rejected for its ABI, for `async` or `const`, or on the target platform. [ABIs and restrictions for C-variadic functions](c-variadic-abis-and-restrictions.md).
- Open when checking which attributes have an effect on a function, or when putting `#[cfg]` on a single argument. [Attributes on functions and attributes on function parameters](attributes-on-functions-and-parameters.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
