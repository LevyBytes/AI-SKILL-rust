# Float types: parsing with `FromStr`

Written out for `f64`; `f16` and `f32` read their own names there. A line that names types limits what follows to them.

```rust
impl FromStr for f64 {
    fn from_str(src: &str) -> Result<Self, ParseFloatError>;
}
```

Stable since 1.0.0.

Converts a string in base 10 to a float.
Accepts an optional decimal exponent.

This function accepts strings such as

* '3.14'
* '-3.14'
* '2.5E10', or equivalently, '2.5e10'
* '2.5E-10'
* '5.'
* '.5', or, equivalently, '0.5'
* '7'
* '007'
* 'inf', '-inf', '+infinity', 'NaN'

Note that alphabetical characters are not case-sensitive.

Leading and trailing whitespace represent an error.

## Grammar

All strings that adhere to the following [EBNF](https://www.w3.org/TR/REC-xml/#sec-notation) grammar when
lowercased will result in an [`Ok`](../../../result/result-enum/result-enum.md) being returned:

```txt
Float  ::= Sign? ( 'inf' | 'infinity' | 'nan' | Number )
Number ::= ( Digit+ |
             Digit+ '.' Digit* |
             Digit* '.' Digit+ ) Exp?
Exp    ::= 'e' Sign? Digit+
Sign   ::= [+-]
Digit  ::= [0-9]
```

## Arguments

* src - A string

## Return value

`Err(ParseFloatError)` if the string did not represent a valid
number. Otherwise, `Ok(n)` where `n` is the closest
representable floating-point number to the number represented
by `src` (following the same rules for rounding as for the
results of primitive operations).

Source: [`float_parse.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/float_parse.rs#L76).
