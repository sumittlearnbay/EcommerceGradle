# AuraLang Parser Test Matrix

This document defines the test cases required to ensure the parser is robust, correct, and provides good diagnostics.

---

| Category | Test Case Description | Example Snippet | Expected Outcome |
|---|---|---|---|
| **Valid Syntax** |
| Core | Simple `let` statement with integer literal. | `let x = 100;` | PASS (Correct AST) |
| Core | Function declaration with parameters and return type. | `fn add(a: Int, b: Int) -> Int { ... }` | PASS (Correct AST) |
| Expressions | Deeply nested arithmetic with correct precedence. | `let y = 2 * (3 + 4);` | PASS (Correct AST: `*` is top-level) |
| Control Flow | Nested `if/else if/else` statements. | `if a { ... } else if b { ... } else { ... }` | PASS (Correct AST) |
| Loops | `for` loop over an identifier. | `for item in my_list { ... }` | PASS (Correct AST) |
| Loops | `while` loop with `break` and `continue`. | `while true { if x { continue; } break; }` | PASS (Correct AST) |
| Enums & Match | `enum` declaration and an exhaustive `match`. | `enum A { B, C } match x { A::B => 1, A::C => 2 }` | PASS (Correct AST) |
| Structs | Struct declaration and initialization. | `struct P {x:Int} let p = P{x:1};` | PASS (Correct AST) |
| Generics | Generic struct declaration and instantiation. | `struct Box<T> {v:T} let b = Box<Int>{v:1};` | PASS (Correct AST) |
| **Invalid Syntax** |
| Statements | `let` statement missing an equals sign. | `let x 5;` | FAIL (Error: "Expected '='") |
| Expressions | Unbalanced parentheses. | `let x = (5 + 2;` | FAIL (Error: "Expected ')'") |
| Declarations | Function missing a body. | `fn my_func();` | FAIL (Error: "Expected '{'") |
| Control Flow | `break` statement outside of a loop. | `if true { break; }` | FAIL (Semantic Error, not Parser Error) |
| Types | Malformed type annotation. | `let x: Int Int = 5;` | FAIL (Error: "Unexpected token 'Int'") |
| **Edge Cases** |
| Whitespace | Code with excessive newlines and tabs. | `let    x   = \n\n  5;` | PASS (Correct AST) |
| Comments | Comments interspersed in expressions. | `let x = 1 + /* comment */ 2;` | PASS (Correct AST) |
| File Handling | Empty source file. | `` | PASS (Empty AST) |
| File Handling | File with only comments and whitespace. | `// My program\n\n` | PASS (Empty AST) |
| **Nested Constructs** |
| Nesting | `match` expression inside a `for` loop, inside an `if`. | `if true { for i in l { match i { ... } } }` | PASS (Correct AST) |
| Nesting | Deeply nested function calls. | `a(b(c(d(1))));` | PASS (Correct AST) |
| **Error Recovery** |
| Recovery | Two separate syntax errors in one file. | `let x = 5 +; let y = 6 *;` | FAIL (Reports *both* errors) |
| **Large Files** |
| Scalability | A file with 10,000+ lines of valid statements. | `let a=1; let b=2; ... (10k times)` | PASS (Parses without stack overflow or excessive delay) |
