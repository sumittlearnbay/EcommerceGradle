// Legacy Parser and Lexer
use crate::ast::{Stmt, Token, Expr, Function};
use aura_shared::{Value, BytecodeProgram, FunctionBlock, Opcode};
use std::collections::HashMap;

// --- Lexer ---
pub fn lex(source: &str) -> Vec<Token> {
    let mut tokens = Vec::new();
    let clean_source = source.replace("with module", "module");
    let chars: Vec<char> = clean_source.chars().collect();
    let mut i = 0;

    while i < chars.len() {
        let c = chars[i];
        if c.is_whitespace() { i += 1; continue; }
        if c == '/' && chars.get(i+1) == Some(&'/') {
            while i < chars.len() && chars[i] != '\n' { i += 1; }
            continue;
        }

        match c {
            '(' => { tokens.push(Token::LeftParen); i += 1; },
            ')' => { tokens.push(Token::RightParen); i += 1; },
            '{' => { tokens.push(Token::LeftBrace); i += 1; },
            '}' => { tokens.push(Token::RightBrace); i += 1; },
            '[' => { tokens.push(Token::LeftBracket); i += 1; },
            ']' => { tokens.push(Token::RightBracket); i += 1; },
            ';' => { tokens.push(Token::Semicolon); i += 1; },
            ',' => { tokens.push(Token::Comma); i += 1; },
            '.' => { tokens.push(Token::Dot); i += 1; },
            '+' => { tokens.push(Token::Plus); i += 1; },
            '-' => {
                if chars.get(i+1) == Some(&'>') { tokens.push(Token::Arrow); i += 2; }
                else { tokens.push(Token::Minus); i += 1; }
            },
            '*' => { tokens.push(Token::Star); i += 1; },
            ':' => {
                if chars.get(i+1) == Some(&':') { tokens.push(Token::DoubleColon); i += 2; }
                else { tokens.push(Token::Colon); i += 1; }
            },
            '<' => {
                if chars.get(i+1) == Some(&'=') { tokens.push(Token::LessThanOrEqual); i += 2; }
                else { i += 1; }
            },
            '=' => {
                if chars.get(i+1) == Some(&'=') { tokens.push(Token::EqualEqual); i += 2; }
                else if chars.get(i+1) == Some(&'>') { i += 2; }
                else { tokens.push(Token::Assign); i += 1; }
            },
            '"' => {
                i += 1;
                let mut s = String::new();
                while i < chars.len() && chars[i] != '"' {
                    s.push(chars[i]);
                    i += 1;
                }
                i += 1;
                tokens.push(Token::StrLit(s));
            },
            _ => {
                if c.is_digit(10) {
                    let mut num = String::new();
                    while i < chars.len() && chars[i].is_digit(10) {
                        num.push(chars[i]);
                        i += 1;
                    }
                    tokens.push(Token::IntLit(num.parse().unwrap()));
                } else if c.is_alphabetic() || c == '_' {
                    let mut ident = String::new();
                    while i < chars.len() && (chars[i].is_alphanumeric() || chars[i] == '_' || chars[i] == '.') {
                        ident.push(chars[i]);
                        i += 1;
                    }
                    match ident.as_str() {
                        "module" => tokens.push(Token::Module),
                        "fn" => tokens.push(Token::Fn),
                        "let" => tokens.push(Token::Let),
                        "entity" => tokens.push(Token::Entity),
                        "struct" => tokens.push(Token::Struct),
                        "trait" => tokens.push(Token::Trait),
                        "impl" => tokens.push(Token::Impl),
                        "enum" => tokens.push(Token::Enum),
                        "match" => tokens.push(Token::Match),
                        "if" => tokens.push(Token::If),
                        "else" => tokens.push(Token::Else),
                        "return" => tokens.push(Token::Return),
                        "for" => tokens.push(Token::For),
                        "while" => tokens.push(Token::While),
                        "break" => tokens.push(Token::Break),
                        "continue" => tokens.push(Token::Continue),
                        "true" => tokens.push(Token::BoolLit(true)),
                        "false" => tokens.push(Token::BoolLit(false)),
                        _ => tokens.push(Token::Ident(ident)),
                    }
                } else {
                    i += 1;
                }
            }
        }
    }
    tokens
}

// --- Parser ---
pub struct Parser {
    tokens: Vec<Token>,
    pos: usize,
}

impl Parser {
    pub fn new(tokens: Vec<Token>) -> Self {
        Self { tokens, pos: 0 }
    }

    pub fn peek(&self) -> Option<&Token> {
        self.tokens.get(self.pos)
    }

    fn advance(&mut self) -> Option<Token> {
        if self.pos < self.tokens.len() {
            let t = self.tokens[self.pos].clone();
            self.pos += 1;
            Some(t)
        } else {
            None
        }
    }

    fn expect(&mut self, expected: Token) -> Result<(), String> {
        if let Some(t) = self.advance() {
            if t != expected {
                return Err(format!("Expected {:?}, found {:?}", expected, t));
            }
        } else {
            return Err(format!("Expected {:?}, hit EOF", expected));
        }
        Ok(())
    }

    fn parse_expr(&mut self) -> Result<Expr, String> {
        self.parse_assignment()
    }

    fn parse_assignment(&mut self) -> Result<Expr, String> {
        self.parse_comparison()
    }

    fn parse_comparison(&mut self) -> Result<Expr, String> {
        let mut expr = self.parse_additive()?;
        while let Some(Token::LessThanOrEqual) | Some(Token::EqualEqual) = self.peek() {
            let op = self.advance().unwrap();
            let right = self.parse_additive()?;
            expr = Expr::Binary(Box::new(expr), op, Box::new(right));
        }
        Ok(expr)
    }

    fn parse_additive(&mut self) -> Result<Expr, String> {
        let mut expr = self.parse_multiplicative()?;
        while let Some(Token::Plus) | Some(Token::Minus) = self.peek() {
            let op = self.advance().unwrap();
            let right = self.parse_multiplicative()?;
            expr = Expr::Binary(Box::new(expr), op, Box::new(right));
        }
        Ok(expr)
    }

    fn parse_multiplicative(&mut self) -> Result<Expr, String> {
        let mut expr = self.parse_primary()?;
        while let Some(Token::Star) = self.peek() {
            let op = self.advance().unwrap();
            let right = self.parse_primary()?;
            expr = Expr::Binary(Box::new(expr), op, Box::new(right));
        }
        Ok(expr)
    }

    fn parse_primary(&mut self) -> Result<Expr, String> {
        let tok = self.advance().ok_or("Unexpected end of input")?;
        match tok {
            Token::IntLit(n) => Ok(Expr::Literal(Value::Int(n))),
            Token::StrLit(s) => Ok(Expr::Literal(Value::Str(s))),
            Token::BoolLit(b) => Ok(Expr::Literal(Value::Boolean(b))),
            Token::Ident(name) => {
                if let Some(Token::LeftParen) = self.peek() {
                    self.advance();
                    let mut args = Vec::new();
                    if self.peek() != Some(&Token::RightParen) {
                        loop {
                            args.push(self.parse_expr()?);
                            if self.peek() == Some(&Token::Comma) {
                                self.advance();
                            } else {
                                break;
                            }
                        }
                    }
                    self.expect(Token::RightParen)?;

                    if name == "List" {
                        Ok(Expr::Literal(Value::List(Vec::new())))
                    } else if name == "Map" {
                        Ok(Expr::Literal(Value::Map(HashMap::new())))
                    } else if name == "Set" {
                        Ok(Expr::Literal(Value::Set(std::collections::HashSet::new())))
                    } else {
                        Ok(Expr::Call(name, args))
                    }
                } else if let Some(Token::LeftBrace) = self.peek() {
                    self.advance();
                    let mut fields = HashMap::new();
                    if self.peek() != Some(&Token::RightBrace) {
                        loop {
                            if let Some(Token::Ident(f_name)) = self.advance() {
                                self.expect(Token::Colon)?;
                                let f_expr = self.parse_expr()?;
                                fields.insert(f_name, f_expr);
                            }
                            if self.peek() == Some(&Token::Comma) {
                                self.advance();
                            } else {
                                break;
                            }
                        }
                    }
                    self.expect(Token::RightBrace)?;
                    Ok(Expr::Instantiate(name, fields))
                } else {
                    let mut current_expr = Expr::Variable(name.clone());
                    while let Some(Token::Dot) | Some(Token::DoubleColon) = self.peek() {
                        let op = self.advance().unwrap();
                        if let Some(Token::Ident(member)) = self.advance() {
                            if let Some(Token::LeftParen) = self.peek() {
                                self.advance();
                                let mut args = Vec::new();
                                if self.peek() != Some(&Token::RightParen) {
                                    loop {
                                        args.push(self.parse_expr()?);
                                        if self.peek() == Some(&Token::Comma) {
                                            self.advance();
                                        } else {
                                            break;
                                        }
                                    }
                                }
                                self.expect(Token::RightParen)?;

                                if member == "add" {
                                    current_expr = Expr::Call(String::from("add"), vec![current_expr, args[0].clone()]);
                                } else if member == "put" {
                                    current_expr = Expr::Call(String::from("put"), vec![current_expr, args[0].clone(), args[1].clone()]);
                                } else if member == "size" {
                                    current_expr = Expr::Call(String::from("size"), vec![current_expr]);
                                } else if member == "toString" || member == "show" {
                                    current_expr = Expr::Call(member, vec![current_expr]);
                                }
                            } else {
                                if op == Token::DoubleColon {
                                    current_expr = Expr::EnumLiteral(name.clone(), member);
                                } else {
                                    current_expr = Expr::GetField(Box::new(current_expr), member);
                                }
                            }
                        }
                    }
                    Ok(current_expr)
                }
            }
            _ => Err(format!("Unsupported factor block primary terminal: {:?}", tok)),
        }
    }

    pub fn parse_stmt(&mut self) -> Result<Stmt, String> {
        match self.peek() {
            Some(Token::Let) => {
                self.advance();
                if let Some(Token::Ident(name)) = self.advance() {
                    self.expect(Token::Assign)?;
                    let expr = self.parse_expr()?;
                    if self.peek() == Some(&Token::Semicolon) {
                        self.advance();
                    }
                    Ok(Stmt::Let(name, expr))
                } else {
                    Err("Expected variable identifier token binding signature.".to_string())
                }
            }
            Some(Token::Return) => {
                self.advance();
                let expr = if self.peek() != Some(&Token::Semicolon) {
                    Some(self.parse_expr()?)
                } else {
                    None
                };
                if self.peek() == Some(&Token::Semicolon) {
                    self.advance();
                }
                Ok(Stmt::Return(expr))
            }
            Some(Token::If) => {
                self.advance();
                let cond = self.parse_expr()?;
                self.expect(Token::LeftBrace)?;
                let mut body = Vec::new();
                while self.peek() != Some(&Token::RightBrace) && self.peek().is_some() {
                    body.push(self.parse_stmt()?);
                }
                self.expect(Token::RightBrace)?;
                let mut else_body = Vec::new();
                if self.peek() == Some(&Token::Else) {
                    self.advance();
                    self.expect(Token::LeftBrace)?;
                    while self.peek() != Some(&Token::RightBrace) && self.peek().is_some() {
                        else_body.push(self.parse_stmt()?);
                    }
                    self.expect(Token::RightBrace)?;
                }
                Ok(Stmt::If(cond, body, else_body))
            }
            _ => {
                let expr = self.parse_expr()?;
                if self.peek() == Some(&Token::Semicolon) {
                    self.advance();
                }
                Ok(Stmt::Expr(expr))
            }
        }
    }
}

pub fn run_legacy_parser(source: &str) -> Result<Vec<Stmt>, String> {
    let tokens = lex(source);
    let mut parser = Parser::new(tokens);
    let mut stmts = Vec::new();
    while parser.peek().is_some() {
        stmts.push(parser.parse_stmt()?);
    }
    Ok(stmts)
}
