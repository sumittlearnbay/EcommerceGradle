package com.example.apigateway.auth;

import io.jsonwebtoken.Jwts;
import io.jsonwebtoken.SignatureAlgorithm;
import io.jsonwebtoken.security.Keys;
import jakarta.validation.constraints.NotBlank;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import javax.crypto.SecretKey;
import java.nio.charset.StandardCharsets;
import java.util.*;
import java.util.concurrent.ConcurrentHashMap;

@RestController
@RequestMapping("/auth")
public class AuthController {

    // ✅ Use one constant only
    private static final String SECRET = "this_is_a_demo_secret_key_change_me_1234567890";

    private final Map<String, String> registeredUsers = new ConcurrentHashMap<>();
    private final Set<String> blacklistedTokens = ConcurrentHashMap.newKeySet();

    @PostMapping("/register")
    public ResponseEntity<?> register(@RequestBody RegisterRequest req) {
        if (req.email == null || req.password == null ||
            req.email.isBlank() || req.password.isBlank()) {
            return ResponseEntity.badRequest().body(Map.of("error", "Email and password are required."));
        }

        if (registeredUsers.containsKey(req.email)) {
            return ResponseEntity.status(HttpStatus.CONFLICT)
                    .body(Map.of("error", "User already exists."));
        }

        registeredUsers.put(req.email, req.password);
        return ResponseEntity.ok(Map.of("message", "User registered successfully.", "email", req.email));
    }

    @PostMapping("/token")
    public ResponseEntity<?> token(@RequestBody LoginRequest req) 
    {
        if (req.email == null || req.password == null ||
            req.email.isBlank() || req.password.isBlank()) {
            return ResponseEntity.badRequest().body(Map.of("error", "Invalid credentials."));
        }

        String storedPassword = registeredUsers.get(req.email);
        if (storedPassword == null || !storedPassword.equals(req.password)) {
            return ResponseEntity.status(HttpStatus.UNAUTHORIZED)
                    .body(Map.of("error", "Invalid email or password."));
        }

        SecretKey key = Keys.hmacShaKeyFor(SECRET.getBytes(StandardCharsets.UTF_8)); // ✅ use constant
        String jwt = Jwts.builder()
                .setSubject(req.email)
                .setIssuedAt(new Date())
                .setExpiration(new Date(System.currentTimeMillis() + 3600_000)) // 1 hour
                .signWith(key, SignatureAlgorithm.HS256)
                .compact();

        System.out.println("Loaded token: " + jwt);
        return ResponseEntity.ok(Map.of(
                "access_token", jwt,
                "token_type", "Bearer",
                "expires_in", 3600
        ));
    }

    @PostMapping("/logout")
    public ResponseEntity<?> logout(@RequestHeader(value = "Authorization", required = false) String authHeader) {
        if (authHeader == null || !authHeader.startsWith("Bearer ")) {
            return ResponseEntity.badRequest().body(Map.of("error", "Missing or invalid Authorization header."));
        }

        String token = authHeader.substring(7);
        blacklistedTokens.add(token);
        return ResponseEntity.ok(Map.of("message", "User logged out successfully."));
    }

    @GetMapping("/validate")
    public ResponseEntity<?> validate(@RequestHeader("Authorization") String authHeader) {
        if (authHeader == null || !authHeader.startsWith("Bearer ")) {
            return ResponseEntity.status(HttpStatus.UNAUTHORIZED).body(Map.of("error", "Invalid token format."));
        }

        String token = authHeader.substring(7);
        if (blacklistedTokens.contains(token)) {
            return ResponseEntity.status(HttpStatus.UNAUTHORIZED).body(Map.of("error", "Token has been revoked."));
        }

        try {
            SecretKey key = Keys.hmacShaKeyFor(SECRET.getBytes(StandardCharsets.UTF_8)); // ✅ use constant
            var claims = Jwts.parserBuilder().setSigningKey(key).build().parseClaimsJws(token).getBody();
            return ResponseEntity.ok(Map.of("valid", true, "user", claims.getSubject()));
        } catch (Exception e) {
            return ResponseEntity.status(HttpStatus.UNAUTHORIZED).body(Map.of("error", "Invalid or expired token."));
        }
    }

    public static class RegisterRequest {
        public @NotBlank String email;
        public @NotBlank String password;
    }

    public static class LoginRequest {
        public @NotBlank String email;
        public @NotBlank String password;
    }
}
