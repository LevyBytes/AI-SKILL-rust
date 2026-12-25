# Moved and copied types

r[expr.move]

r[expr.move.intro]
When a place expression is evaluated in a value expression context, or is bound by value in a pattern, it denotes the value held _in_ that memory location.

r[expr.move.copy]
If the type of that value implements [`Copy`](../../special-types-and-traits/operators-drop-copy-clone-and-termination.md#copy), then the value will be copied.

r[expr.move.requires-sized]
In the remaining situations, if that type is [`Sized`](../../special-types-and-traits/send-sync-auto-traits-and-sized.md#sized), then it may be possible to move the value.

r[expr.move.movable-place]
Only the following place expressions may be moved out of:

* [Variables](../../memory-allocation-and-variables.md) which are not currently borrowed.
* [Temporary values](place-and-value-expressions.md#temporaries).
* [Fields](field-access-expressions.md) of a place expression which can be moved out of and don't implement [`Drop`](../../special-types-and-traits/operators-drop-copy-clone-and-termination.md#drop).
* The result of [dereferencing](operator-expressions/the-dereference-operator.md) an expression with type [`Box<T>`](../../special-types-and-traits/smart-pointers-cells-and-markers.md#boxt) and that can also be moved out of.

r[expr.move.deinitialization]
After moving out of a place expression that evaluates to a local variable, the location is deinitialized and cannot be read from again until it is reinitialized.

r[expr.move.place-invalid]
In all other cases, trying to use a place expression in a value expression context is an error.

Source: [`expressions`](https://doc.rust-lang.org/1.100.1/reference/expressions.html#moved-and-copied-types).
