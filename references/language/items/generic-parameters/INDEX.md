# Generic parameters

- Open when declaring `<'a, T, const N: usize>` and the order or allowed positions are in question. [Generic parameters: order, defaults and attributes](generic-parameters.md).
- Open when an item is generic over a number, `char` or `bool` and the use of that parameter is rejected. [Const generics: parameters and allowed types](const-generic-parameters-and-allowed-types.md).
- Open when passing `{ N + 1 }` or `_` as an argument, or when a name is taken for a type instead of a constant. [Const arguments, braces and unused parameters, with the inferred `_` argument](const-arguments-braces-and-inference.md).
- Open when a bound is on a compound type such as `Option<T>: Debug`, or does not mention any parameter. [Where clauses](where-clauses.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
