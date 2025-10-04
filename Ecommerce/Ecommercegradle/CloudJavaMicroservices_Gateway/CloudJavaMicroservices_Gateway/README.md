
# Cloud Java Microservices — Gateway + Eureka + JWT + Feign (Maven)

Modules:
- **service-registry** (Eureka Server) — port 8761
- **api-gateway** (Spring Cloud Gateway + JWT validation) — port 8080
- **auth-service** (issues JWT tokens) — port 8085
- **user-service** — port 8081
- **product-service** — port 8082
- **order-service** — port 8083
- **payment-service** — port 8084

### Build
```bash
mvn clean package
```

### Run order (separate terminals)
```bash
mvn -pl service-registry spring-boot:run
mvn -pl api-gateway spring-boot:run
mvn -pl auth-service spring-boot:run
mvn -pl user-service spring-boot:run
mvn -pl product-service spring-boot:run
mvn -pl order-service spring-boot:run
mvn -pl payment-service spring-boot:run
```

### Get JWT token
```bash
curl -X POST http://localhost:8080/auth/token -H "Content-Type: application/json" -d '{"email":"alice@example.com","password":"secret"}'
# => use access_token as Bearer for subsequent calls
```

### Through the Gateway (Authorization: Bearer <token>)
```bash
# create user
curl -H "Authorization: Bearer <token>" -H "Content-Type: application/json" -d '{"name":"Alice","email":"alice@example.com"}' http://localhost:8080/user-service/api/users

# create product
curl -H "Authorization: Bearer <token>" -H "Content-Type: application/json" -d '{"name":"Book","price":12.5}' http://localhost:8080/product-service/api/products

# create order
curl -H "Authorization: Bearer <token>" -H "Content-Type: application/json" -d '{"userId":1,"productId":1,"quantity":2}' http://localhost:8080/order-service/api/orders

# order details (inter-service lookup via Feign + Eureka)
curl -H "Authorization: Bearer <token>" http://localhost:8080/order-service/api/orders/1/details
```

**Notes**
- Gateway validates JWT (HS256) using `security.jwt.secret` configured in both gateway and auth-service.
- Gateway uses discovery locator (`lb://`) so routes are `/{service-id}/...`.
- order-service uses **OpenFeign** to call user-service and product-service via service IDs.
- All services register with Eureka server.
- For production: rotate secrets, add refresh tokens, and enforce user/password verification.
