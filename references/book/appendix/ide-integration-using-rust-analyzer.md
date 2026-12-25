# IDE Integration Using `rust-analyzer`

To help with IDE integration, the Rust community recommends using
[`rust-analyzer`](https://rust-analyzer.github.io). This tool is a set of
compiler-centric utilities that speak [Language Server Protocol](http://langserver.org/), which is a specification for IDEs and programming languages to
communicate with each other. Different clients can use `rust-analyzer`, such as
[the Rust analyzer plug-in for Visual Studio Code](https://marketplace.visualstudio.com/items?itemName=rust-lang.rust-analyzer).

Visit the `rust-analyzer` project’s [home page](https://rust-analyzer.github.io)
for installation instructions, then install the language server support in your
particular IDE. Your IDE will gain capabilities such as autocompletion, jump to
definition, and inline errors.

Source: [`appendix-04`](https://doc.rust-lang.org/1.100.1/book/appendix-04-useful-development-tools.html#ide-integration-using-rust-analyzer).
