# Primitive type `fn`: function pointers

- Open when passing a function or a closure without captures as a pointer, or a nullable callback as `Option<fn()>`. [Primitive type `fn`: safe and unsafe function pointers](fn-type.md).
- Open when writing the type of a pointer to a C function, or asking which ABI applies when `extern` names none. [Primitive type `fn`: the ABI in a function pointer type](abi.md).
- Open when declaring a foreign function that takes a variable number of arguments. [Primitive type `fn`: variadic functions](variadic-functions.md).
- Open when asking why a function name or `&bar` is not a pointer yet, or why the value that the name denotes has size zero. [Primitive type `fn`: creating function pointers from function names](creating-function-pointers.md).
- Open when storing the address of a function as `usize`, or making such an address callable again. [Primitive type `fn`: casting to and from integers](casting-to-and-from-integers.md).
- Open when calling a function through a pointer of another signature and checking whether that is undefined behavior. [Primitive type `fn`: ABI compatibility between two signatures](abi-compatibility.md).
- Open when a cast between signatures differs only in types such as `u32` and `i32`, `bool` and `u8`, or a wrapper struct. [Primitive type `fn`: general properties of ABI compatibility and types that lack it](general-properties-of-abi-compatibility.md).
- Open when a bound needs `Copy`, `Debug` or `Fn` for a function pointer, or `==` between two of them is unreliable. [Primitive type `fn`: trait implementations and comparing function pointers](trait-implementations.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
