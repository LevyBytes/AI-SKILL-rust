# Trait variance and vtable resolution

But traits aren't only used with objects.
They're also used when deciding whether a given impl satisfies a given trait bound.
To set the scene here, imagine I had a function:

```rust,ignore
fn convertAll<A,T:ConvertTo<A>>(v: &[T]) { ... }
```

Now imagine that I have an implementation of `ConvertTo` for `Object`:

```rust,ignore
impl ConvertTo<i32> for Object { ... }
```

And I want to call `convertAll` on an array of strings.
Suppose further that for whatever reason I specifically supply the value of
`String` for the type parameter `T`:

```rust,ignore
let mut vector = vec!["string", ...];
convertAll::<i32, String>(vector);
```

Is this legal?
To put another way, can we apply the `impl` for `Object` to the type `String`?
The answer is yes, but to see why, we have to expand out what will happen:

- `convertAll` will create a pointer to one of the entries in the
  vector, which will have type `&String`
- It will then call the impl of `convertTo()` that is intended for use with objects.
  This has the type `fn(self: &Object) -> i32`.

  It is OK to provide a value for `self` of type `&String` because `&String <: &Object`.

OK, so intuitively we want this to be legal, so let's bring this back
to variance and see whether we are computing the correct result.
We must first figure out how to phrase the question "is an impl for
`Object,i32` usable where an impl for `String,i32` is expected?"

Maybe it's helpful to think of a dictionary-passing implementation of type classes.
In that case, `convertAll()` takes an implicit parameter representing the impl.
In short, we *have* an impl of type:

```text
V_O = ConvertTo<i32> for Object
```

And the function prototype expects an impl of type:

```text
V_S = ConvertTo<i32> for String
```

As with any argument, this is legal if the type of the value given
(`V_O`) is a subtype of the type expected (`V_S`).
So is `V_O <: V_S`?
The answer will depend on the variance of the various parameters.
In this case, because the `Self` parameter is contravariant and `A` is
covariant, it means that:

```text
V_O <: V_S iff
    i32 <: i32
    String <: Object
```

These conditions are satisfied and so we are happy.

Source: [`variance`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/variance.md#trait-variance-and-vtable-resolution).
