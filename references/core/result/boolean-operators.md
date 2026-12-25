# `Result`: truth tables of `and`, `or`, `and_then` and `or_else`

## Boolean operators

These methods treat the [`Result`](result-enum/result-enum.md) as a boolean value, where [`Ok`](result-enum/result-enum.md)
acts like [`true`](../primitive-types/bool-type/bool-type.md) and [`Err`](result-enum/result-enum.md) acts like [`false`](../primitive-types/bool-type/bool-type.md). There are two
categories of these methods: ones that take a [`Result`](result-enum/result-enum.md) as input, and
ones that take a function as input (to be lazily evaluated).

The [`and`](result-enum/and-and-and-then.md#and) and [`or`](result-enum/or-and-or-else.md#or) methods take another [`Result`](result-enum/result-enum.md) as input, and
produce a [`Result`](result-enum/result-enum.md) as output. The [`and`](result-enum/and-and-and-then.md#and) method can produce a
[`Result<U, E>`](result-enum/result-enum.md) value having a different inner type `U` than
[`Result<T, E>`](result-enum/result-enum.md). The [`or`](result-enum/or-and-or-else.md#or) method can produce a [`Result<T, F>`](result-enum/result-enum.md)
value having a different error type `F` than [`Result<T, E>`](result-enum/result-enum.md).

| method  | self     | input     | output   |
|---------|----------|-----------|----------|
| [`and`](result-enum/and-and-and-then.md#and) | `Err(e)` | (ignored) | `Err(e)` |
| [`and`](result-enum/and-and-and-then.md#and) | `Ok(x)`  | `Err(d)`  | `Err(d)` |
| [`and`](result-enum/and-and-and-then.md#and) | `Ok(x)`  | `Ok(y)`   | `Ok(y)`  |
| [`or`](result-enum/or-and-or-else.md#or)  | `Err(e)` | `Err(d)`  | `Err(d)` |
| [`or`](result-enum/or-and-or-else.md#or)  | `Err(e)` | `Ok(y)`   | `Ok(y)`  |
| [`or`](result-enum/or-and-or-else.md#or)  | `Ok(x)`  | (ignored) | `Ok(x)`  |

The [`and_then`](result-enum/and-and-and-then.md#and_then) and [`or_else`](result-enum/or-and-or-else.md#or_else) methods take a function as input, and
only evaluate the function when they need to produce a new value. The
[`and_then`](result-enum/and-and-and-then.md#and_then) method can produce a [`Result<U, E>`](result-enum/result-enum.md) value having a
different inner type `U` than [`Result<T, E>`](result-enum/result-enum.md). The [`or_else`](result-enum/or-and-or-else.md#or_else) method
can produce a [`Result<T, F>`](result-enum/result-enum.md) value having a different error type `F`
than [`Result<T, E>`](result-enum/result-enum.md).

| method       | self     | function input | function result | output   |
|--------------|----------|----------------|-----------------|----------|
| [`and_then`](result-enum/and-and-and-then.md#and_then) | `Err(e)` | (not provided) | (not evaluated) | `Err(e)` |
| [`and_then`](result-enum/and-and-and-then.md#and_then) | `Ok(x)`  | `x`            | `Err(d)`        | `Err(d)` |
| [`and_then`](result-enum/and-and-and-then.md#and_then) | `Ok(x)`  | `x`            | `Ok(y)`         | `Ok(y)`  |
| [`or_else`](result-enum/or-and-or-else.md#or_else)  | `Err(e)` | `e`            | `Err(d)`        | `Err(d)` |
| [`or_else`](result-enum/or-and-or-else.md#or_else)  | `Err(e)` | `e`            | `Ok(y)`         | `Ok(y)`  |
| [`or_else`](result-enum/or-and-or-else.md#or_else)  | `Ok(x)`  | (not provided) | (not evaluated) | `Ok(x)`  |

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs).
