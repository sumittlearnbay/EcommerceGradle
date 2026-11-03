# AuraLang Grammar Specification (De Facto)

This document specifies the grammar currently supported by the hand-written parser in `aura-cli/src/parser.rs`.

---

## Supported Grammar

The parser successfully handles a simple, C-style language subset.

- **Top-Level Declarations**: A file is parsed as a flat list of declarations. The parser logic is not in the `parser.rs` file itself but in the `main` loop of `compiler_main.rs`, which iterates through tokens.
  - `module <name>`
  - `fn <name>(...) { ... }`
  - `entity <name> { ... }`
  - `struct <name> { ... }`
- **Statements (`Stmt`)**:
  - `let <name> = <expr>;`
  - `return <expr>;`
  - `if <expr> { ... } else { ... }`
  - `<expr>;` (Expression statements)
- **Expressions (`Expr`)**:
  - **Literals**: Integers, Strings, Booleans (`true`, `false`).
  - **Variables**: e.g., `x`
  - **Binary Operations**: Follows standard precedence (`*` > `+`/`-` > `==`/`<=`).
  - **Function Calls**: `my_func(arg1, arg2)`
  - **Struct Instantiation**: `MyStruct { field1: value1, ... }`
  - **Field Access**: `my_struct.field`

## Unsupported Grammar

The parser completely fails to parse the following, despite some keywords existing in the lexer.

- **Enums**: `enum Color { Red, Green }` is not parsed.
- **Match Expressions**: `match x { ... }` is not parsed.
- **Loops**: `for`, `while`, `break`, `continue` are not parsed.
- **Traits and Implementations**: `trait Greeter { ... }`, `impl Greeter for Person { ... }` are not parsed.
- **Generics**: `struct Box<T> { ... }` is not parsed.
- **Nested Declarations**: The parser logic in `main` does not support nested functions, structs, etc.
- **Imports**: No concept of an `import` or `use` statement.

## Ambiguous Grammar

- **Method Calls vs. Field Access**: The parser's logic for `.` is ambiguous and relies on hardcoded hacks. It peeks ahead for a `(` to decide if it's a method call or a field access. This is brittle.
  - **File**: `aura-cli/src/parser.rs:262-284`
  - **Example**: `my_obj.do_thing()` is parsed differently from `my_obj.field`.
- **Collection Initializers**: `List<Int>()` is not a generic instantiation but a hardcoded function call that creates a `Value::List`. This will conflict with a proper generics implementation.
  - **File**: `aura-cli/src/parser.rs:236-238`

## Error-Prone Grammar & Implementation

- **`::` Operator**: The `DoubleColon` token is parsed as a hack to create a string literal for enum variants, which is incorrect. `Rank::Architect` is parsed as `Expr::Literal(Value::Str("Architect"))`. This prevents `::` from being used for namespacing or static methods.
  - **File**: `aura-cli/src/parser.rs:277`
- **No Error Recovery**: The parser `panic!`s or returns the first `Err` it encounters. It cannot report multiple errors or continue parsing to find more issues.
- **Recursive Descent Precedence**: The operator precedence is implemented via chained function calls (`parse_comparison` -> `parse_additive` -> ...). This is a classic but rigid way to handle precedence and is difficult to extend with new operators.
- **Top-Level Parsing Loop**: The main parsing logic is not in the `Parser` struct but in the `main` function, which manually iterates tokens to find top-level declarations like `fn` and `entity`. This is a major architectural flaw.
  - **File**: `aura-cli/src/compiler_main.rs:408-505`
