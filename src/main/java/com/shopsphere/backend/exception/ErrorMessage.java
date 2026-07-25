package com.shopsphere.backend.exception;

import java.util.Date;
import lombok.*;

@Getter
@Setter
@AllArgsConstructor
@NoArgsConstructor
@Builder
public class ErrorMessage {
    private Date timestamp;
    private int status;
    private String error;
    private String message;
    private String path;
}
