package com.servicenow.itsm.exception;

import jakarta.servlet.http.HttpServletRequest;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.validation.FieldError;
import org.springframework.web.bind.MethodArgumentNotValidException;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

import java.util.List;

@RestControllerAdvice
public class GlobalExceptionHandler {

    private static final Logger log = LoggerFactory.getLogger(GlobalExceptionHandler.class);

    @ExceptionHandler(ServiceNowAuthException.class)
    public ResponseEntity<ErrorResponse> handleAuthException(ServiceNowAuthException ex, HttpServletRequest request) {
        log.error("ServiceNow authentication error: {}", ex.getMessage(), ex);
        int status = ex.getStatusCode() != null ? ex.getStatusCode().value() : HttpStatus.UNAUTHORIZED.value();
        ErrorResponse errorResponse = new ErrorResponse(
                status,
                "ServiceNow Authentication Failed",
                ex.getMessage(),
                request.getRequestURI()
        );
        return ResponseEntity.status(status).body(errorResponse);
    }

    @ExceptionHandler(ServiceNowApiException.class)
    public ResponseEntity<ErrorResponse> handleApiException(ServiceNowApiException ex, HttpServletRequest request) {
        log.error("ServiceNow API error: {}", ex.getMessage(), ex);
        int status = ex.getStatusCode() != null ? ex.getStatusCode().value() : HttpStatus.BAD_GATEWAY.value();
        ErrorResponse errorResponse = new ErrorResponse(
                status,
                "ServiceNow Integration Error",
                ex.getMessage(),
                request.getRequestURI()
        );
        return ResponseEntity.status(status).body(errorResponse);
    }

    @ExceptionHandler(MethodArgumentNotValidException.class)
    public ResponseEntity<ErrorResponse> handleValidationException(MethodArgumentNotValidException ex, HttpServletRequest request) {
        List<String> details = ex.getBindingResult().getFieldErrors().stream()
                .map(FieldError::getDefaultMessage)
                .toList();

        ErrorResponse errorResponse = new ErrorResponse(
                HttpStatus.BAD_REQUEST.value(),
                "Validation Error",
                "Invalid request payload",
                request.getRequestURI(),
                details
        );
        return ResponseEntity.badRequest().body(errorResponse);
    }

    @ExceptionHandler(Exception.class)
    public ResponseEntity<ErrorResponse> handleGenericException(Exception ex, HttpServletRequest request) {
        log.error("Unexpected error occurred: {}", ex.getMessage(), ex);
        ErrorResponse errorResponse = new ErrorResponse(
                HttpStatus.INTERNAL_SERVER_ERROR.value(),
                "Internal Server Error",
                ex.getMessage(),
                request.getRequestURI()
        );
        return ResponseEntity.status(HttpStatus.INTERNAL_SERVER_ERROR).body(errorResponse);
    }
}
