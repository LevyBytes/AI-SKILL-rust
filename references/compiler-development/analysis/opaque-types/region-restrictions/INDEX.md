# Region restrictions on opaque type arguments

- Open when a defining use passes a concrete type, as in `Opaque<()>`, or repeats a parameter. [Opaque type arguments: restrictions on type and const generics](type-and-const-arguments.md).
- Open when the same lifetime or `'static` is used twice in the arguments of an opaque type. [Uniqueness restriction on lifetime arguments and its exception](uniqueness-of-lifetime-arguments.md).
- Open when an existential lifetime, as in `Opaque<'_>`, appears in a defining use. [Universal lifetimes restriction](universal-lifetimes-restriction.md).
- Open when the opaque type is defined inside a closure, coroutine or inline const body. [Closure restrictions on external regions](closure-restrictions.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
