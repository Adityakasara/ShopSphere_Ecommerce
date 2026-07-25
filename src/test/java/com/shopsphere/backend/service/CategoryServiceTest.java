package com.shopsphere.backend.service;

import com.shopsphere.backend.dto.CategoryDto;
import com.shopsphere.backend.entity.Category;
import com.shopsphere.backend.exception.CategoryNotFoundException;
import com.shopsphere.backend.repository.CategoryRepository;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import java.util.Arrays;
import java.util.List;
import java.util.Optional;
import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.*;

@ExtendWith(MockitoExtension.class)
public class CategoryServiceTest {

    @Mock
    private CategoryRepository categoryRepository;

    @InjectMocks
    private CategoryService categoryService;

    private Category category;

    @BeforeEach
    public void setup() {
        category = Category.builder()
                .id(1L)
                .name("Electronics")
                .description("Devices and gadgets")
                .build();
    }

    @Test
    public void testGetAllCategories() {
        when(categoryRepository.findAll()).thenReturn(Arrays.asList(category));
        
        List<CategoryDto> result = categoryService.getAllCategories();
        
        assertNotNull(result);
        assertEquals(1, result.size());
        assertEquals("Electronics", result.get(0).getName());
        verify(categoryRepository, times(1)).findAll();
    }

    @Test
    public void testGetCategoryByIdSuccess() {
        when(categoryRepository.findById(1L)).thenReturn(Optional.of(category));
        
        CategoryDto result = categoryService.getCategoryById(1L);
        
        assertNotNull(result);
        assertEquals("Electronics", result.getName());
    }

    @Test
    public void testGetCategoryByIdNotFound() {
        when(categoryRepository.findById(1L)).thenReturn(Optional.empty());
        
        assertThrows(CategoryNotFoundException.class, () -> categoryService.getCategoryById(1L));
    }

    @Test
    public void testCreateCategorySuccess() {
        CategoryDto inputDto = CategoryDto.builder().name("Electronics").description("Devices").build();
        when(categoryRepository.existsByName("Electronics")).thenReturn(false);
        when(categoryRepository.save(any(Category.class))).thenReturn(category);

        CategoryDto result = categoryService.createCategory(inputDto);

        assertNotNull(result);
        assertEquals(1L, result.getId());
        verify(categoryRepository, times(1)).save(any(Category.class));
    }

    @Test
    public void testCreateCategoryAlreadyExists() {
        CategoryDto inputDto = CategoryDto.builder().name("Electronics").build();
        when(categoryRepository.existsByName("Electronics")).thenReturn(true);

        assertThrows(IllegalArgumentException.class, () -> categoryService.createCategory(inputDto));
    }
}
