# Defining an error type

Sometimes it simplifies the code to mask all of the different errors with a
single type of error.  We'll show this with a custom error.

Rust allows us to define our own error types. In general, a "good" error type:

* Represents different errors with the same type
* Presents nice error messages to the user
* Is easy to compare with other types
  * Good: `Err(EmptyVec)`
  * Bad: `Err("Please use a vector with at least one element".to_owned())`
* Can hold information about the error
  * Good: `Err(BadChar(c, position))`
  * Bad: `Err("+ cannot be used here".to_owned())`
* Composes well with other errors

The full example is in [defining-an-error-type-example.rs](../../../assets/by-example/defining-an-error-type-example.rs), 49 lines. It is marked `editable` upstream.

Source: [`define_error_type`](https://doc.rust-lang.org/1.100.1/rust-by-example/error/multiple_error_types/define_error_type.html).
