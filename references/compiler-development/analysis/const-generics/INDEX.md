# Const generics

- Open when matching on a `ty::Const` and comparing its variants with those of `TyKind`. [Kinds of const arguments: `ConstKind`](kinds-of-const-arguments.md).
- Open when an expression such as `1 + 1` is used as an array length or const argument. [Anon consts and their desugaring](anon-consts-and-their-desugaring.md).
- Open when "generic parameters may not be used in const operations" or a similar error is involved, or HIR ty lowering has to reject one. [Anon consts: enforcing lack of generic parameters](enforcing-lack-of-generic-parameters.md).
- Open when a const parameter's own type mentions generics, as in `const N: [u8; M]`. [Anon consts: incompatibilities with `generic_const_parameter_types`](incompatibilities-with-generic-const-types.md).
- Open when a const argument has a different type from its parameter, such as a `bool` array length. [Checking types of const arguments: `ConstArgHasType`](checking-types-of-const-arguments.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
