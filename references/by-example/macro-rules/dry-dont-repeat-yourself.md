# DRY (Don't Repeat Yourself)

Macros allow writing DRY code by factoring out the common parts of functions
and/or test suites. Here is an example that implements and tests the `+=`, `*=`
and `-=` operators on `Vec<T>`:

The full example is in [dry-dont-repeat-yourself-example.rs](../../../assets/by-example/dry-dont-repeat-yourself-example.rs), 57 lines. It is marked `editable` upstream.

```shell
$ rustc --test dry.rs && ./dry
running 3 tests
test test::mul_assign ... ok
test test::add_assign ... ok
test test::sub_assign ... ok

test result: ok. 3 passed; 0 failed; 0 ignored; 0 measured
```

Source: [`dry`](https://doc.rust-lang.org/1.100.1/rust-by-example/macros/dry.html).
