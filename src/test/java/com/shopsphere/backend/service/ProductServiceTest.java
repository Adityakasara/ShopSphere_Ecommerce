package com.shopsphere.backend.service;

import com.shopsphere.backend.dto.*;
import com.shopsphere.backend.entity.*;
import com.shopsphere.backend.exception.*;
import com.shopsphere.backend.repository.*;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import java.math.BigDecimal;
import java.util.Collections;
import java.util.Optional;
import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
public class ProductServiceTest {

    @Mock
    private ProductRepository productRepository;

    @Mock
    private CategoryRepository categoryRepository;

    @InjectMocks
    private ProductService productService;

    private Category category;
    private Product product;

    @BeforeEach
    public void setup() {
        category = Category.builder()
                .id(1L)
                .name("Electronics")
                .description("Devices")
                .build();

        product = Product.builder()
                .id(10L)
                .name("Smartphone")
                .description("High-end mobile device")
                .price(new BigDecimal("799.99"))
                .stock(50)
                .category(category)
                .build();
    }

    @Test
    public void testGetProductByIdSuccess() {
        when(productRepository.findById(10L)).thenReturn(Optional.of(product));
        
        ProductDto result = productService.getProductById(10L);
        
        assertNotNull(result);
        assertEquals("Smartphone", result.getName());
        assertEquals(new BigDecimal("799.99"), result.getPrice());
    }

    @Test
    public void testGetProductByIdNotFound() {
        when(productRepository.findById(10L)).thenReturn(Optional.empty());
        
        assertThrows(ProductNotFoundException.class, () -> productService.getProductById(10L));
    }

    @Test
    public void testCreateProductSuccess() {
        ProductRequest request = ProductRequest.builder()
                .name("Smartphone")
                .description("High-end mobile device")
                .price(new BigDecimal("799.99"))
                .stock(50)
                .categoryId(1L)
                .build();

        when(categoryRepository.findById(1L)).thenReturn(Optional.of(category));
        when(productRepository.save(any(Product.class))).thenReturn(product);

        ProductDto result = productService.createProduct(request);

        assertNotNull(result);
        assertEquals(10L, result.getId());
        assertEquals("Smartphone", result.getName());
        verify(productRepository, times(1)).save(any(Product.class));
    }

    @Test
    public void testCreateProductCategoryNotFound() {
        ProductRequest request = ProductRequest.builder()
                .name("Smartphone")
                .categoryId(99L)
                .price(new BigDecimal("799.99"))
                .stock(50)
                .build();

        when(categoryRepository.findById(99L)).thenReturn(Optional.empty());

        assertThrows(CategoryNotFoundException.class, () -> productService.createProduct(request));
    }
}
