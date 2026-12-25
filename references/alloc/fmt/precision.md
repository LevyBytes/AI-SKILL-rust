# `std::fmt`: precision with `.N`, `.N$` and `.*`

## Precision

For non-numeric types, this can be considered a "maximum width". If the resulting string is
longer than this width, then it is truncated down to this many characters and that truncated
value is emitted with proper `fill`, `alignment` and `width` if those parameters are set.

For integral types, this is ignored.

For floating-point types, this indicates how many digits after the decimal point should be
printed.

There are three possible ways to specify the desired `precision`:

1. An integer `.N`:

   the integer `N` itself is the precision.

2. An integer or name followed by dollar sign `.N$`:

   use the value of format *argument* `N` (which must be a `usize`) as the precision.
   An integer refers to a positional argument, and a name refers to a named argument.

3. An asterisk `.*`:

   `.*` means that this `{...}` is associated with *two* format inputs rather than one:
   - If a format string in the fashion of `{:<spec>.*}` is used, then the first input holds
     the `usize` precision, and the second holds the value to print.
   - If a format string in the fashion of `{<arg>:<spec>.*}` is used, then the `<arg>` part
     refers to the value to print, and the `precision` is taken like it was specified with an
     omitted positional parameter (`{}` instead of `{<arg>:}`).

For example, the following calls all print the same thing `Hello x is 0.01000`:

```rust
// Hello {arg 0 ("x")} is {arg 1 (0.01) with precision specified inline (5)}
println!("Hello {0} is {1:.5}", "x", 0.01);

// Hello {arg 1 ("x")} is {arg 2 (0.01) with precision specified in arg 0 (5)}
println!("Hello {1} is {2:.0$}", 5, "x", 0.01);

// Hello {arg 0 ("x")} is {arg 2 (0.01) with precision specified in arg 1 (5)}
println!("Hello {0} is {2:.1$}", "x", 5, 0.01);

// Hello {next arg -> arg 0 ("x")} is {second of next two args -> arg 2 (0.01) with precision
//                          specified in first of next two args -> arg 1 (5)}
println!("Hello {} is {:.*}",    "x", 5, 0.01);

// Hello {arg 1 ("x")} is {arg 2 (0.01) with precision
//                          specified in next arg -> arg 0 (5)}
println!("Hello {1} is {2:.*}",  5, "x", 0.01);

// Hello {next arg -> arg 0 ("x")} is {arg 2 (0.01) with precision
//                          specified in next arg -> arg 1 (5)}
println!("Hello {} is {2:.*}",   "x", 5, 0.01);

// Hello {next arg -> arg 0 ("x")} is {arg "number" (0.01) with precision specified
//                          in arg "prec" (5)}
println!("Hello {} is {number:.prec$}", "x", prec = 5, number = 0.01);
```

While these:

```rust
println!("{}, `{name:.*}` has 3 fractional digits", "Hello", 3, name=1234.56);
println!("{}, `{name:.*}` has 3 characters", "Hello", 3, name="1234.56");
println!("{}, `{name:>8.*}` has 3 right-aligned characters", "Hello", 3, name="1234.56");
```

print three significantly different things:

```text
Hello, `1234.560` has 3 fractional digits
Hello, `123` has 3 characters
Hello, `     123` has 3 right-aligned characters
```

When truncating these values, Rust uses [round half-to-even](https://en.wikipedia.org/wiki/Rounding#Rounding_half_to_even),
which is the default rounding mode in IEEE 754.
For example,

```rust
print!("{0:.1$e}", 12345, 3);
print!("{0:.1$e}", 12355, 3);
```

Would return:

```text
1.234e4
1.236e4
```

Source: [`fmt.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/fmt.rs).
