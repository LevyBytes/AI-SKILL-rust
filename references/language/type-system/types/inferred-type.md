# Inferred type `_`

r[type.inferred]

r[type.inferred.syntax]

```grammar,types
InferredType -> `_`
```

r[type.inferred.intro]
The inferred type asks the compiler to infer the type if possible based on the surrounding information available.

> [!EXAMPLE]
> The inferred type is often used in generic arguments:
>
> ```rust
> let x: Vec<_> = (0..10).collect();
> ```

r[type.inferred.constraint]
The inferred type cannot be used in item signatures.

Source: [`inferred`](https://doc.rust-lang.org/1.100.1/reference/types/inferred.html).
