# Parser Technical Debt Report

This report identifies specific instances of hardcoded logic, shortcuts, and architectural flaws in the current parser that must be removed to build a production-quality compiler.

---

### 1. Top-Level Parsing Logic in `main`

- **Location**: `aura-cli/src/compiler_main.rs:408-505`
- **Debt**: The primary control flow of the parser is not in the `Parser` struct but in the `main` function. This `while` loop manually iterates through tokens to find top-level keywords like `fn`, `module`, and `entity`.
- **Impact**:
    - **Prevents Nested Declarations**: A function cannot be defined inside another function because the loop is not recursive.
    - **Unmaintainable**: It splits parsing logic across two different files and architectural layers.
    - **Not a Real Parser**: This is not how production parsers are built. A proper parser should have a `parse_program` or `parse_declaration` method that recursively descends from the top of the file.

### 2. Hardcoded Collection Initializers

- **Location**: `aura-cli/src/parser.rs:236-238`
- **Debt**: The parser has a hardcoded `if/else if` chain to detect the identifiers `List`, `Map`, and `Set`.
    ```rust
    if name == "List" { Expr::Literal(Value::List(Vec::new())) }
    else if name == "Map" { Expr::Literal(Value::Map(HashMap::new())) }
    else if name == "Set" { Expr::Literal(Value::Set(std::collections::HashSet::new())) }
    else { Expr::Call(name, args) }
    ```
- **Impact**:
    - **Conflicts with Generics**: This logic will break as soon as proper generic parsing (`List<Int>`) is introduced.
    - **Inflexible**: Adding a new built-in collection type requires modifying the parser's core logic.

### 3. Hardcoded Method Call Transformation

- **Location**: `aura-cli/src/parser.rs:268-271`
- **Debt**: The parser explicitly checks for method names like `"add"`, `"put"`, `"size"`, and `"toString"` to transform the AST into a specific `Expr::Call` shape.
    ```rust
    if member == "add" { current_expr = Expr::Call(String::from("add"), vec![current_expr, args[0].clone()]); }
    else if member == "put" { current_expr = Expr::Call(String::from("put"), vec![current_expr, args[0].clone(), args[1].clone()]); }
    // ... and so on
    ```
- **Impact**:
    - **Not Scalable**: Every new method on a built-in type requires adding a new `else if` branch.
    - **Incorrect AST**: The AST for `my_list.add(1)` should represent a method call on an object, not a global function call `add(my_list, 1)`. This transformation forces incorrect semantics onto the rest of the compiler.

### 4. `::` Operator String Literal Hack

- **Location**: `aura-cli/src/parser.rs:277`
- **Debt**: The parser incorrectly handles the `::` token by converting the right-hand side directly into a string literal.
    ```rust
    if op == Token::DoubleColon {
        current_expr = Expr::Literal(Value::Str(member));
    }
    ```
- **Impact**:
    - **Fundamentally Wrong**: This is not what `::` means. It completely prevents the use of `::` for namespacing or static methods.
    - **Blocks Enum Implementation**: It's a hack specifically for `Rank::Architect`, but it prevents a proper `Expr::EnumVariant` AST node from being created.

### 5. Ad-hoc Token Consumption in `main`

- **Location**: `aura-cli/src/compiler_main.rs:430-488`
- **Debt**: The `main` loop uses a manual `ptr` index to scan through tokens to find function bodies, parameters, and struct fields. This is a fragile, ad-hoc parser implemented on the fly.
- **Impact**:
    - **Bug-Prone**: This style of manual index management is highly susceptible to off-by-one errors and infinite loops.
    - **Duplicates Logic**: This is a second, partial parser running alongside the `Parser` struct, leading to duplicated and inconsistent logic.
