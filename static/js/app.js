// Standalone Demo Mock Data for GitHub Pages & Offline Preview
const MOCK_CATEGORIES = [
  { id: 1, name: "Electronics", description: "High-tech gadgets, smartphones, laptops, audio gear, and wearables." },
  { id: 2, name: "Fashion & Apparel", description: "Premium designer clothing, sneakers, backpacks, and accessories." },
  { id: 3, name: "Home & Kitchen", description: "Essential kitchen appliances, blenders, coffee makers, and smart home vacuums." },
  { id: 4, name: "Fitness & Outdoors", description: "Exercise equipment, dumbbells, GPS cyclocomputers, and insulated flasks." }
];

const MOCK_PRODUCTS = [
  {
    id: 1,
    name: "MacBook Pro 16\" (M3 Max)",
    description: "Apple MacBook Pro 16-inch with M3 Max chip, 36GB Unified Memory, 1TB SSD storage. Liquid Retina XDR display, Space Black finish.",
    price: 299900.00,
    stock: 15,
    categoryId: 1,
    categoryName: "Electronics",
    images: [{ imageUrl: "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=800&auto=format&fit=crop&q=80", isPrimary: true }]
  },
  {
    id: 2,
    name: "iPhone 15 Pro (128GB)",
    description: "Apple iPhone 15 Pro in Natural Titanium. Features a strong and light titanium design, A17 Pro chip, customizable Action button, and advanced 48MP camera system.",
    price: 129900.00,
    stock: 30,
    categoryId: 1,
    categoryName: "Electronics",
    images: [{ imageUrl: "https://images.unsplash.com/photo-1510557880182-3d4d3cba35a5?w=800&auto=format&fit=crop&q=80", isPrimary: true }]
  },
  {
    id: 3,
    name: "Sony WH-1000XM5 Headphones",
    description: "Industry-leading noise canceling with two processors and 8 microphones. Magnificent audio quality with newly developed driver unit.",
    price: 29990.00,
    stock: 25,
    categoryId: 1,
    categoryName: "Electronics",
    images: [{ imageUrl: "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=800&auto=format&fit=crop&q=80", isPrimary: true }]
  },
  {
    id: 4,
    name: "Apple Watch Series 9 GPS",
    description: "Apple Watch Series 9 with Midnight Aluminum Case and Midnight Sport Band. Advanced health features, bright Always-On Retina display, and double-tap gesture control.",
    price: 41900.00,
    stock: 20,
    categoryId: 1,
    categoryName: "Electronics",
    images: [{ imageUrl: "https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?w=800&auto=format&fit=crop&q=80", isPrimary: true }]
  },
  {
    id: 5,
    name: "Nike Air Max 270 Sneakers",
    description: "Nike Air Max 270 Men\x27s Running Shoes. Featuring Nike\x27s biggest heel Air unit yet, delivering a super-soft ride.",
    price: 12995.00,
    stock: 40,
    categoryId: 2,
    categoryName: "Fashion & Apparel",
    images: [{ imageUrl: "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=800&auto=format&fit=crop&q=80", isPrimary: true }]
  },
  {
    id: 6,
    name: "Patagonia Torrentshell Jacket",
    description: "Patagonia Torrentshell 3L Rain Jacket. Simple and unpretentious, it provides 3-layer H2No Performance Standard waterproof/breathable comfort.",
    price: 9999.00,
    stock: 18,
    categoryId: 2,
    categoryName: "Fashion & Apparel",
    images: [{ imageUrl: "https://images.unsplash.com/photo-1551028719-00167b16eac5?w=800&auto=format&fit=crop&q=80", isPrimary: true }]
  },
  {
    id: 7,
    name: "Keurig K-Classic Coffee Maker",
    description: "Keurig K-Classic Single Serve K-Cup Pod Coffee Brewer. Brews multiple K-Cup pod sizes (6, 8, 10 oz.) to ensure your perfect cup.",
    price: 6999.00,
    stock: 22,
    categoryId: 3,
    categoryName: "Home & Kitchen",
    images: [{ imageUrl: "https://images.unsplash.com/photo-1517256064527-09c53b2d0bc6?w=800&auto=format&fit=crop&q=80", isPrimary: true }]
  },
  {
    id: 8,
    name: "Bowflex Adjustable Dumbbells",
    description: "Bowflex SelectTech 552 Adjustable Dumbbells. Replaces up to 15 pairs of dumbbells. Adjusts from 5 lbs up to 52.5 lbs in 2.5 lb increments.",
    price: 34900.00,
    stock: 8,
    categoryId: 4,
    categoryName: "Fitness & Outdoors",
    images: [{ imageUrl: "https://images.unsplash.com/photo-1638536532686-d610adfc8e5c?w=800&auto=format&fit=crop&q=80", isPrimary: true }]
  }
];

// API endpoints prefix
const API_URL = "";

// Global state
let state = {
  token: localStorage.getItem("token") || null,
  refreshToken: localStorage.getItem("refreshToken") || null,
  user: JSON.parse(localStorage.getItem("user")) || null,
  activeView: "home",
  products: [],
  categories: [],
  cart: { items: [], totalPrice: 0, totalItems: 0 },
  wishlist: [],
  selectedProduct: null,
  activeCategory: null,
  searchQuery: "",
  sortBy: "id",
  sortOrder: "asc",
  page: 0,
  size: 8,
  totalPages: 1
};

// Initialize
document.addEventListener("DOMContentLoaded", () => {
  initApp();
});

function initApp() {
  setupEventListeners();
  updateAuthUI();
  fetchCategories();
  fetchProducts();
  
  if (state.token) {
    fetchCart();
    fetchWishlist();
  }
  
  // Show default view
  navigate("home");
}

// Helpers
function showToast(message, type = "success") {
  const container = document.getElementById("toast-container");
  const toast = document.createElement("div");
  toast.className = `toast toast-${type}`;
  toast.innerText = message;
  container.appendChild(toast);
  
  setTimeout(() => {
    toast.style.animation = "slideIn 0.3s ease reverse forwards";
    setTimeout(() => {
      toast.remove();
    }, 300);
  }, 3000);
}

// Global API Helper
async function apiCall(endpoint, method = "GET", body = null, authRequired = false) {
  const headers = {
    "Content-Type": "application/json"
  };
  
  if (authRequired) {
    if (!state.token) {
      showToast("Please log in first.", "error");
      navigate("home");
      showModal("login-modal");
      throw new Error("No authorization token");
    }
    headers["Authorization"] = `Bearer ${state.token}`;
  }
  
  const options = {
    method,
    headers
  };
  
  if (body) {
    options.body = JSON.stringify(body);
  }
  
  try {
    const response = await fetch(`${API_URL}${endpoint}`, options);
    
    if (response.status === 401 && authRequired) {
      // Access token expired, attempt refresh
      const refreshed = await attemptTokenRefresh();
      if (refreshed) {
        // Retry original request
        headers["Authorization"] = `Bearer ${state.token}`;
        return await apiCall(endpoint, method, body, authRequired);
      } else {
        logout();
        throw new Error("Session expired, logged out");
      }
    }
    
    if (!response.ok) {
      const errorData = await response.json().catch(() => ({ detail: "Unknown error occurred" }));
      throw new Error(errorData.detail || "API request failed");
    }
    
    return await response.json();
  } catch (error) {
    console.error(`API Call failed: ${endpoint}`, error);
    showToast(error.message, "error");
    throw error;
  }
}

async function attemptTokenRefresh() {
  if (!state.refreshToken) return false;
  try {
    const response = await fetch(`${API_URL}/auth/refresh`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ refreshToken: state.refreshToken })
    });
    if (response.ok) {
      const data = await response.json();
      state.token = data.accessToken;
      state.refreshToken = data.refreshToken;
      localStorage.setItem("token", state.token);
      localStorage.setItem("refreshToken", state.refreshToken);
      return true;
    }
  } catch (err) {
    console.error("Token refresh failed", err);
  }
  return false;
}

// Router navigation
function navigate(view) {
  state.activeView = view;
  
  // Toggle sections
  document.querySelectorAll("main > section").forEach(section => {
    if (section.id === `${view}-section`) {
      section.classList.remove("hidden");
    } else {
      section.classList.add("hidden");
    }
  });
  
  // Toggle nav links active state
  document.querySelectorAll(".nav-link").forEach(link => {
    if (link.dataset.view === view) {
      link.classList.add("active");
    } else {
      link.classList.remove("active");
    }
  });
  
  // Specific view data fetching
  if (view === "home") {
    fetchProducts();
  } else if (view === "cart") {
    fetchCart();
  } else if (view === "wishlist") {
    fetchWishlist();
  } else if (view === "profile") {
    fetchUserProfile();
    fetchOrderHistory();
  } else if (view === "admin") {
    fetchAdminDashboard();
  }
  
  window.scrollTo(0, 0);
}

// Modals
function showModal(modalId) {
  document.getElementById(modalId).classList.add("active");
}

function hideModal(modalId) {
  document.getElementById(modalId).classList.remove("active");
}

// Auth Actions
async function login(username, password) {
  try {
    const data = await apiCall("/auth/login", "POST", { username, password });
    state.token = data.token;
    state.refreshToken = data.refreshToken;
    state.user = {
      id: data.id,
      username: data.username,
      email: data.email,
      roles: data.roles
    };
    
    localStorage.setItem("token", state.token);
    localStorage.setItem("refreshToken", state.refreshToken);
    localStorage.setItem("user", JSON.stringify(state.user));
    
    showToast(`Welcome back, ${data.username}!`);
    updateAuthUI();
    hideModal("login-modal");
    
    fetchCart();
    fetchWishlist();
    navigate("home");
  } catch (err) {
    // Error already toasted
  }
}

async function register(payload) {
  try {
    await apiCall("/auth/register", "POST", payload);
    showToast("Registration successful! Please log in.");
    hideModal("register-modal");
    showModal("login-modal");
  } catch (err) {}
}

function logout() {
  if (state.token) {
    apiCall("/auth/logout", "POST", null, true).catch(() => {});
  }
  state.token = null;
  state.refreshToken = null;
  state.user = null;
  state.cart = { items: [], totalPrice: 0, totalItems: 0 };
  state.wishlist = [];
  
  localStorage.removeItem("token");
  localStorage.removeItem("refreshToken");
  localStorage.removeItem("user");
  
  showToast("Logged out successfully.");
  updateAuthUI();
  navigate("home");
}

function updateAuthUI() {
  const loginBtn = document.getElementById("nav-login-btn");
  const userMenu = document.getElementById("nav-user-menu");
  const profileLink = document.getElementById("nav-profile-link");
  const adminLink = document.getElementById("nav-admin-link");
  const welcomeText = document.getElementById("welcome-user-name");
  
  if (state.token && state.user) {
    loginBtn.classList.add("hidden");
    userMenu.classList.remove("hidden");
    if (profileLink) profileLink.classList.remove("hidden");
    welcomeText.innerText = state.user.username;
    
    const isAdmin = state.user.roles.includes("ROLE_ADMIN");
    if (isAdmin) {
      adminLink.classList.remove("hidden");
    } else {
      adminLink.classList.add("hidden");
    }
  } else {
    loginBtn.classList.remove("hidden");
    userMenu.classList.add("hidden");
    if (profileLink) profileLink.classList.add("hidden");
    adminLink.classList.add("hidden");
  }
  
  updateCartBadge();
}

// Products Catalog API
async function fetchProducts() {
  let endpoint = `/products?page=${state.page}&size=${state.size}&sortBy=${state.sortBy}&sortOrder=${state.sortOrder}`;
  if (state.activeCategory) {
    endpoint += `&categoryId=${state.activeCategory}`;
  }
  if (state.searchQuery) {
    endpoint += `&search=${encodeURIComponent(state.searchQuery)}`;
  }
  
  try {
    const data = await apiCall(endpoint);
    state.products = data.content;
    state.totalPages = data.totalPages;
    renderProducts();
    renderPagination();
  } catch (err) {
    // Fallback to standalone mock catalog
    let filtered = MOCK_PRODUCTS.slice();
    if (state.activeCategory) {
      filtered = filtered.filter(p => p.categoryId === Number(state.activeCategory));
    }
    if (state.searchQuery) {
      const q = state.searchQuery.toLowerCase();
      filtered = filtered.filter(p => p.name.toLowerCase().includes(q) || p.description.toLowerCase().includes(q));
    }
    state.products = filtered;
    state.totalPages = Math.ceil(filtered.length / state.size) || 1;
    renderProducts();
    renderPagination();
  }
}

async function fetchCategories() {
  try {
    const data = await apiCall("/categories");
    state.categories = data;
    renderCategories();
  } catch (err) {
    state.categories = MOCK_CATEGORIES;
    renderCategories();
  }
}

// Rendering Products
function renderProducts() {
  const grid = document.getElementById("products-grid");
  grid.innerHTML = "";
  
  if (state.products.length === 0) {
    grid.innerHTML = `<div style="grid-column: 1/-1; text-align: center; color: var(--text-secondary); padding: 3rem;">No products found matches your criteria.</div>`;
    return;
  }
  
  state.products.forEach(p => {
    const primaryImg = p.images.find(img => img.isPrimary)?.imageUrl || "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400";
    const isInWishlist = state.wishlist.some(item => item.id === p.id);
    
    const card = document.createElement("div");
    card.className = "product-card glass-panel";
    card.innerHTML = `
      <div class="product-img-container">
        <img class="product-img" src="${primaryImg}" alt="${p.name}">
        <button class="wishlist-add-btn ${isInWishlist ? 'in-wishlist' : ''}" data-id="${p.id}">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="${isInWishlist ? 'currentColor' : 'none'}" stroke="currentColor" stroke-width="2">
            <path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path>
          </svg>
        </button>
      </div>
      <div class="product-info">
        <span class="product-cat">${p.categoryName || 'General'}</span>
        <h3 class="product-name" data-id="${p.id}">${p.name}</h3>
        <div class="product-meta">
          <span class="product-price">₹${Number(p.price).toFixed(2)}</span>
          <button class="btn-primary add-to-cart-quick" data-id="${p.id}">Add to Cart</button>
        </div>
      </div>
    `;
    
    grid.appendChild(card);
  });
}

function renderCategories() {
  const container = document.getElementById("categories-bar");
  container.innerHTML = `<button class="category-chip ${state.activeCategory === null ? 'active' : ''}" data-id="all">All</button>`;
  
  state.categories.forEach(c => {
    const activeClass = state.activeCategory === c.id ? "active" : "";
    container.innerHTML += `<button class="category-chip ${activeClass}" data-id="${c.id}">${c.name}</button>`;
  });
}

function renderPagination() {
  const pagination = document.getElementById("products-pagination");
  pagination.innerHTML = "";
  
  if (state.totalPages <= 1) return;
  
  for (let i = 0; i < state.totalPages; i++) {
    const btn = document.createElement("button");
    btn.className = `category-chip ${state.page === i ? 'active' : ''}`;
    btn.innerText = i + 1;
    btn.onclick = () => {
      state.page = i;
      fetchProducts();
    };
    pagination.appendChild(btn);
  }
}

// Shopping Cart Functions
async function fetchCart() {
  if (!state.token) return;
  try {
    const data = await apiCall("/cart", "GET", null, true);
    state.cart = data;
    updateCartBadge();
    if (state.activeView === "cart") {
      renderCart();
    }
  } catch (err) {}
}

function updateCartBadge() {
  const badge = document.getElementById("cart-badge");
  if (state.token && state.cart.totalItems > 0) {
    badge.classList.remove("hidden");
    badge.innerText = state.cart.totalItems;
  } else {
    badge.classList.add("hidden");
  }
}

async function quickAddToCart(productId) {
  if (!state.token) {
    showToast("Please login first to shop.", "error");
    showModal("login-modal");
    return;
  }
  try {
    const data = await apiCall("/cart/add", "POST", { productId, quantity: 1 }, true);
    state.cart = data;
    updateCartBadge();
    showToast("Added item to shopping cart!");
  } catch (err) {}
}

async function modifyCartQty(productId, qty) {
  if (qty <= 0) {
    await removeCartItem(productId);
    return;
  }
  try {
    const data = await apiCall("/cart/update", "PUT", { productId, quantity: qty }, true);
    state.cart = data;
    updateCartBadge();
    renderCart();
  } catch (err) {}
}

async function removeCartItem(productId) {
  try {
    const data = await apiCall(`/cart/remove?productId=${productId}`, "DELETE", null, true);
    state.cart = data;
    updateCartBadge();
    renderCart();
    showToast("Removed item from cart.");
  } catch (err) {}
}

function renderCart() {
  const container = document.getElementById("cart-items-list");
  const subtotal = document.getElementById("cart-subtotal");
  const total = document.getElementById("cart-total");
  const placeOrderBtn = document.getElementById("cart-place-order-btn");
  
  container.innerHTML = "";
  
  if (state.cart.items.length === 0) {
    container.innerHTML = `<div style="text-align: center; color: var(--text-secondary); padding: 3rem;">Your Shopping Cart is empty.</div>`;
    subtotal.innerText = "₹0.00";
    total.innerText = "₹0.00";
    placeOrderBtn.classList.add("hidden");
    return;
  }
  
  placeOrderBtn.classList.remove("hidden");
  
  state.cart.items.forEach(item => {
    const cartEl = document.createElement("div");
    cartEl.className = "cart-item glass-panel";
    cartEl.innerHTML = `
      <div class="cart-item-img-container">
        <img class="cart-item-img" src="https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400" alt="${item.productName}">
      </div>
      <div class="cart-item-info">
        <h4 class="cart-item-name">${item.productName}</h4>
        <span class="cart-item-price">₹${Number(item.productPrice).toFixed(2)}</span>
      </div>
      <div class="cart-item-qty-control">
        <button class="qty-btn" onclick="modifyCartQty(${item.productId}, ${item.quantity - 1})">-</button>
        <span class="qty-val">${item.quantity}</span>
        <button class="qty-btn" onclick="modifyCartQty(${item.productId}, ${item.quantity + 1})">+</button>
      </div>
      <button class="cart-item-remove" onclick="removeCartItem(${item.productId})">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <polyline points="3 6 5 6 21 6"></polyline>
          <path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"></path>
        </svg>
      </button>
    `;
    container.appendChild(cartEl);
  });
  
  const totalVal = `₹${Number(state.cart.totalPrice).toFixed(2)}`;
  subtotal.innerText = totalVal;
  total.innerText = totalVal;
}

// Wishlist Logic
async function fetchWishlist() {
  if (!state.token) return;
  try {
    const data = await apiCall("/wishlist", "GET", null, true);
    state.wishlist = data;
    if (state.activeView === "wishlist") {
      renderWishlist();
    }
  } catch (err) {}
}

async function toggleWishlist(productId) {
  if (!state.token) {
    showToast("Please login first.", "error");
    showModal("login-modal");
    return;
  }
  
  const inWishlist = state.wishlist.some(item => item.id === productId);
  try {
    if (inWishlist) {
      await apiCall(`/wishlist/${productId}`, "DELETE", null, true);
      showToast("Removed product from wishlist.");
    } else {
      await apiCall(`/wishlist?productId=${productId}`, "POST", null, true);
      showToast("Added product to wishlist!");
    }
    await fetchWishlist();
    fetchProducts();
  } catch (err) {}
}

function renderWishlist() {
  const container = document.getElementById("wishlist-items-list");
  container.innerHTML = "";
  
  if (state.wishlist.length === 0) {
    container.innerHTML = `<div style="grid-column: 1/-1; text-align: center; color: var(--text-secondary); padding: 3rem;">Your wishlist is empty.</div>`;
    return;
  }
  
  state.wishlist.forEach(p => {
    const primaryImg = p.images.find(img => img.isPrimary)?.imageUrl || "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400";
    
    const card = document.createElement("div");
    card.className = "product-card glass-panel";
    card.innerHTML = `
      <div class="product-img-container">
        <img class="product-img" src="${primaryImg}" alt="${p.name}">
        <button class="wishlist-add-btn in-wishlist" onclick="toggleWishlist(${p.id})">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" stroke="currentColor" stroke-width="2">
            <path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path>
          </svg>
        </button>
      </div>
      <div class="product-info">
        <span class="product-cat">${p.categoryName || 'General'}</span>
        <h3 class="product-name" onclick="showProductDetails(${p.id})">${p.name}</h3>
        <div class="product-meta">
          <span class="product-price">₹${Number(p.price).toFixed(2)}</span>
          <button class="btn-primary" onclick="quickAddToCart(${p.id})">Add to Cart</button>
        </div>
      </div>
    `;
    container.appendChild(card);
  });
}

// Product Details Drawer & Reviews Flow
async function showProductDetails(productId) {
  try {
    const product = await apiCall(`/products/${productId}`);
    state.selectedProduct = product;
    
    const modal = document.getElementById("product-detail-modal");
    const container = document.getElementById("product-detail-container");
    
    const primaryImg = product.images.find(img => img.isPrimary)?.imageUrl || "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400";
    const inWishlist = state.wishlist.some(item => item.id === product.id);
    
    container.innerHTML = `
      <div class="product-detail-layout">
        <div style="display:flex; flex-direction:column; gap:1rem;">
          <div class="detail-img-panel">
            <img class="detail-img" id="detail-main-img" src="${primaryImg}" alt="${product.name}">
          </div>
          <div class="detail-thumbnails" style="display:flex; gap:0.5rem; overflow-x:auto; padding:0.25rem 0;">
            ${product.images.map(img => `
              <div class="thumbnail-wrapper ${img.isPrimary ? 'active' : ''}" style="width:70px; height:70px; background:#182235; border:1px solid var(--glass-border); border-radius:var(--border-radius-sm); display:flex; align-items:center; justify-content:center; padding:0.25rem; cursor:pointer; transition:var(--transition-fast);" data-url="${img.imageUrl}">
                <img src="${img.imageUrl}" style="max-width:100%; max-height:100%; object-fit:contain;">
              </div>
            `).join('')}
          </div>
        </div>
        <div class="detail-info">
          <span class="detail-cat">${product.categoryName || 'General'}</span>
          <h2 class="detail-name">${product.name}</h2>
          
          <div class="detail-rating">
            <span id="detail-avg-rating">★ 0.0</span>
            <span class="detail-rating-count" id="detail-reviews-count">(0 reviews)</span>
          </div>
          
          <div class="detail-price">₹${Number(product.price).toFixed(2)}</div>
          <p class="detail-desc">${product.description || 'No description available for this item.'}</p>
          
          <div class="detail-stock">
            Stock availability: 
            <span class="${product.stock > 0 ? 'stock-in' : 'stock-out'}">
              ${product.stock > 0 ? `${product.stock} items left` : 'Out of Stock'}
            </span>
          </div>
          
          <div class="action-row">
            <button class="btn-primary" style="flex: 1; padding: 1rem;" onclick="quickAddToCart(${product.id})" ${product.stock <= 0 ? 'disabled' : ''}>
              ${product.stock > 0 ? 'Add to Shopping Cart' : 'Out of Stock'}
            </button>
            <button class="btn-primary" style="background: var(--bg-tertiary);" onclick="toggleWishlist(${product.id})">
              ${inWishlist ? 'Remove from Wishlist' : 'Add to Wishlist'}
            </button>
          </div>
        </div>
      </div>
      
      <div class="reviews-container">
        <h3 class="reviews-title">Customer Feedback</h3>
        
        <!-- Submit Review (Authenticated Only) -->
        <div class="review-form ${state.token ? '' : 'hidden'}">
          <h4 style="margin-bottom: 0.75rem;">Leave a Product Review</h4>
          <div class="rating-input" id="review-stars-input">
            <span class="star-icon" data-val="1">★</span>
            <span class="star-icon" data-val="2">★</span>
            <span class="star-icon" data-val="3">★</span>
            <span class="star-icon" data-val="4">★</span>
            <span class="star-icon" data-val="5">★</span>
          </div>
          <div class="form-group">
            <textarea id="review-comment-input" rows="3" placeholder="Tell us about your experience with this product..."></textarea>
          </div>
          <button class="btn-primary" onclick="submitProductReview(${product.id})">Submit Review</button>
        </div>
        
        <!-- Review List -->
        <div id="product-reviews-list">
          <div style="text-align: center; color: var(--text-secondary); padding: 1.5rem;">Loading reviews...</div>
        </div>
      </div>
    `;
    
    // Setup click triggers on thumbnails to switch main image
    const thumbnails = container.querySelectorAll(".thumbnail-wrapper");
    thumbnails.forEach(thumb => {
      thumb.onclick = () => {
        thumbnails.forEach(t => t.classList.remove("active"));
        thumb.classList.add("active");
        container.querySelector("#detail-main-img").src = thumb.dataset.url;
      };
    });
    
    showModal("product-detail-modal");
    setupStarRatingInput();
    fetchProductReviews(product.id);
  } catch (err) {}
}

let activeReviewRating = 5;
function setupStarRatingInput() {
  const stars = document.querySelectorAll("#review-stars-input .star-icon");
  stars.forEach(star => {
    star.onclick = () => {
      const val = parseInt(star.dataset.val);
      activeReviewRating = val;
      stars.forEach(s => {
        if (parseInt(s.dataset.val) <= val) {
          s.classList.add("filled");
        } else {
          s.classList.remove("filled");
        }
      });
    };
  });
  // Trigger click on 5th star default
  if (stars.length) stars[4].click();
}

async function fetchProductReviews(productId) {
  try {
    const reviews = await apiCall(`/products/${productId}/reviews`);
    const container = document.getElementById("product-reviews-list");
    const avgRatingSpan = document.getElementById("detail-avg-rating");
    const reviewsCountSpan = document.getElementById("detail-reviews-count");
    
    container.innerHTML = "";
    
    if (reviews.length === 0) {
      container.innerHTML = `<div style="text-align: center; color: var(--text-secondary); padding: 1.5rem;">Be the first to review this product!</div>`;
      avgRatingSpan.innerText = "★ 0.0";
      reviewsCountSpan.innerText = "(0 reviews)";
      return;
    }
    
    let sum = 0;
    reviews.forEach(r => {
      sum += r.rating;
      
      const revEl = document.createElement("div");
      revEl.className = "review-item";
      revEl.innerHTML = `
        <div class="review-header">
          <span class="review-user">${r.username}</span>
          <span class="review-stars">${"★".repeat(r.rating)}${"☆".repeat(5-r.rating)}</span>
        </div>
        <p class="review-comment">${r.comment || 'No comment provided.'}</p>
      `;
      container.appendChild(revEl);
    });
    
    const avg = (sum / reviews.length).toFixed(1);
    avgRatingSpan.innerText = `★ ${avg}`;
    reviewsCountSpan.innerText = `(${reviews.length} review${reviews.length > 1 ? 's' : ''})`;
  } catch (err) {}
}

async function submitProductReview(productId) {
  const comment = document.getElementById("review-comment-input").value;
  try {
    await apiCall("/reviews", "POST", {
      productId,
      rating: activeReviewRating,
      comment
    }, true);
    
    showToast("Review submitted successfully!");
    document.getElementById("review-comment-input").value = "";
    fetchProductReviews(productId);
  } catch (err) {}
}

// Checkout & Orders
function initCheckout() {
  if (state.cart.items.length === 0) {
    showToast("Shopping Cart is empty.", "error");
    return;
  }
  
  const sumItems = document.getElementById("checkout-summary-items");
  const sumTotal = document.getElementById("checkout-summary-total");
  
  sumItems.innerHTML = "";
  state.cart.items.forEach(item => {
    sumItems.innerHTML += `
      <div class="summary-row">
        <span>${item.productName} (x${item.quantity})</span>
        <span>₹${Number(item.subtotal).toFixed(2)}</span>
      </div>
    `;
  });
  
  sumTotal.innerText = `₹${Number(state.cart.totalPrice).toFixed(2)}`;
  navigate("checkout");
}

let pendingCheckoutAddress = "";
let pendingPaymentMethod = "";

async function submitCheckout() {
  const address = document.getElementById("checkout-address").value;
  const payMethod = document.getElementById("checkout-payment").value;
  
  if (!address.trim()) {
    showToast("Please enter a valid shipping address.", "error");
    return;
  }
  
  pendingCheckoutAddress = address;
  pendingPaymentMethod = payMethod;
  
  if (payMethod === "RAZORPAY") {
    // Show Razorpay Modal
    document.getElementById("razorpay-amount").innerText = `₹${Number(state.cart.totalPrice).toFixed(2)}`;
    document.getElementById("razor-card-num").value = "";
    document.getElementById("razor-card-expiry").value = "";
    document.getElementById("razor-card-cvv").value = "";
    document.getElementById("razor-card-name").value = "";
    
    document.getElementById("razor-card-form").classList.remove("hidden");
    document.getElementById("razor-loading-spinner").classList.add("hidden");
    document.getElementById("razor-button-group").classList.remove("hidden");
    
    showModal("razorpay-modal");
  } else {
    // COD Checkout
    await executeOrderCheckout(address, "COD");
  }
}

async function processRazorpaySimulation() {
  const cNum = document.getElementById("razor-card-num").value;
  const cExpiry = document.getElementById("razor-card-expiry").value;
  const cCvv = document.getElementById("razor-card-cvv").value;
  const cName = document.getElementById("razor-card-name").value;
  
  if (!cNum || !cExpiry || !cCvv || !cName) {
    showToast("Please fill out all card details.", "error");
    return;
  }
  
  // Show Loading Spinner and Hide Inputs
  document.getElementById("razor-card-form").classList.add("hidden");
  document.getElementById("razor-button-group").classList.add("hidden");
  document.getElementById("razor-loading-spinner").classList.remove("hidden");
  
  // Wait 2.5s to simulate secure bank transaction call
  setTimeout(async () => {
    hideModal("razorpay-modal");
    await executeOrderCheckout(pendingCheckoutAddress, "RAZORPAY");
  }, 2500);
}

async function executeOrderCheckout(address, method) {
  try {
    const order = await apiCall("/orders", "POST", {
      shippingAddress: address,
      paymentMethod: method
    }, true);
    
    showToast("Order placed successfully!");
    state.cart = { items: [], totalPrice: 0, totalItems: 0 };
    updateCartBadge();
    
    // Clear forms
    document.getElementById("checkout-address").value = "";
    
    // Redirect to profile/history
    navigate("profile");
  } catch (err) {}
}

// User Profile & Order History
async function fetchOrderHistory() {
  try {
    const orders = await apiCall("/orders", "GET", null, true);
    const container = document.getElementById("order-history-list");
    container.innerHTML = "";
    
    if (orders.length === 0) {
      container.innerHTML = `<tr><td colspan="6" style="text-align: center; color: var(--text-secondary); padding: 3rem;">No order history found.</td></tr>`;
      return;
    }
    
    orders.forEach(o => {
      const date = new Date(o.createdAt).toLocaleDateString();
      const statusBadge = o.orderStatus === "CANCELLED" ? "badge-danger" : (o.orderStatus === "DELIVERED" ? "badge-success" : "badge-pending");
      
      const tr = document.createElement("tr");
      tr.innerHTML = `
        <td>#${o.id}</td>
        <td>${date}</td>
        <td>₹${Number(o.totalPrice).toFixed(2)}</td>
        <td><span class="badge ${statusBadge}">${o.orderStatus}</span></td>
        <td><span class="badge ${o.paymentStatus === 'COMPLETED' ? 'badge-success' : 'badge-pending'}">${o.paymentStatus}</span></td>
        <td>
          ${o.orderStatus === 'PLACED' || o.orderStatus === 'PENDING' ? `
            <button class="btn-primary" style="background: var(--danger); padding: 0.4rem 0.8rem; font-size: 0.8rem;" onclick="cancelOrder(${o.id})">Cancel</button>
          ` : '-'}
        </td>
      `;
      container.appendChild(tr);
    });
  } catch (err) {}
}

async function cancelOrder(orderId) {
  if (!confirm(`Are you sure you want to cancel order #${orderId}?`)) return;
  try {
    await apiCall(`/orders/${orderId}/cancel`, "PUT", null, true);
    showToast(`Order #${orderId} has been cancelled.`);
    fetchOrderHistory();
  } catch (err) {}
}

// Admin Operations
async function fetchAdminDashboard() {
  try {
    // 1. Fetch Stats
    const stats = await apiCall("/admin/dashboard/stats", "GET", null, true);
    document.getElementById("stat-revenue").innerText = `₹${Number(stats.totalRevenue).toFixed(2)}`;
    document.getElementById("stat-orders").innerText = stats.totalOrders;
    document.getElementById("stat-products").innerText = stats.totalProducts;
    document.getElementById("stat-users").innerText = stats.totalUsers;
    
    // 2. Fetch Recent Orders
    const orders = await apiCall("/admin/dashboard/recent-orders", "GET", null, true);
    const container = document.getElementById("admin-recent-orders");
    container.innerHTML = "";
    
    if (orders.length === 0) {
      container.innerHTML = `<tr><td colspan="6" style="text-align: center; color: var(--text-secondary); padding: 2rem;">No recent orders.</td></tr>`;
      return;
    }
    
    orders.forEach(o => {
      const date = new Date(o.createdAt).toLocaleDateString();
      const statusBadge = o.orderStatus === "CANCELLED" ? "badge-danger" : (o.orderStatus === "DELIVERED" ? "badge-success" : "badge-pending");
      
      const tr = document.createElement("tr");
      tr.innerHTML = `
        <td>#${o.id}</td>
        <td>User #${o.userId}</td>
        <td>${date}</td>
        <td>₹${Number(o.totalPrice).toFixed(2)}</td>
        <td><span class="badge ${statusBadge}">${o.orderStatus}</span></td>
        <td><span class="badge ${o.paymentStatus === 'COMPLETED' ? 'badge-success' : 'badge-pending'}">${o.paymentStatus}</span></td>
      `;
      container.appendChild(tr);
    });
    
    // 3. Render select categories inside add-product modal
    const catSelect = document.getElementById("admin-product-category");
    catSelect.innerHTML = "";
    state.categories.forEach(c => {
      catSelect.innerHTML += `<option value="${c.id}">${c.name}</option>`;
    });
  } catch (err) {}
}

async function addCategory() {
  const name = document.getElementById("admin-cat-name").value;
  const desc = document.getElementById("admin-cat-desc").value;
  
  if (!name.trim()) {
    showToast("Please enter a category name.", "error");
    return;
  }
  
  try {
    await apiCall("/categories", "POST", { name, description: desc }, true);
    showToast("Category created successfully!");
    document.getElementById("admin-cat-name").value = "";
    document.getElementById("admin-cat-desc").value = "";
    hideModal("admin-category-modal");
    await fetchCategories();
    fetchAdminDashboard();
  } catch (err) {}
}

async function addProduct() {
  const name = document.getElementById("admin-product-name").value;
  const desc = document.getElementById("admin-product-desc").value;
  const price = parseFloat(document.getElementById("admin-product-price").value);
  const stock = parseInt(document.getElementById("admin-product-stock").value);
  const categoryId = parseInt(document.getElementById("admin-product-category").value);
  const imageUrl = document.getElementById("admin-product-image").value;
  
  if (!name.trim() || isNaN(price) || isNaN(stock)) {
    showToast("Please enter all required product fields.", "error");
    return;
  }
  
  const payload = {
    name,
    description: desc,
    price,
    stock,
    categoryId,
    images: imageUrl ? [{ imageUrl, isPrimary: true }] : []
  };
  
  try {
    await apiCall("/products", "POST", payload, true);
    showToast("Product added successfully!");
    
    // Clear forms
    document.getElementById("admin-product-name").value = "";
    document.getElementById("admin-product-desc").value = "";
    document.getElementById("admin-product-price").value = "";
    document.getElementById("admin-product-stock").value = "";
    document.getElementById("admin-product-image").value = "";
    
    hideModal("admin-product-modal");
    fetchProducts();
    fetchAdminDashboard();
  } catch (err) {}
}

// Event Listeners setup
function setupEventListeners() {
  // Navigation Links
  document.querySelectorAll(".nav-link").forEach(link => {
    link.addEventListener("click", (e) => {
      e.preventDefault();
      const view = link.dataset.view;
      navigate(view);
    });
  });
  
  // Quick actions
  document.getElementById("products-grid").addEventListener("click", (e) => {
    const nameEl = e.target.closest(".product-name");
    const cartBtn = e.target.closest(".add-to-cart-quick");
    const wishlistBtn = e.target.closest(".wishlist-add-btn");
    
    if (nameEl) {
      const id = parseInt(nameEl.dataset.id);
      showProductDetails(id);
    } else if (cartBtn) {
      const id = parseInt(cartBtn.dataset.id);
      quickAddToCart(id);
    } else if (wishlistBtn) {
      const id = parseInt(wishlistBtn.dataset.id);
      toggleWishlist(id);
    }
  });
  
  // Category switching
  document.getElementById("categories-bar").addEventListener("click", (e) => {
    const chip = e.target.closest(".category-chip");
    if (chip) {
      const id = chip.dataset.id;
      state.activeCategory = id === "all" ? null : parseInt(id);
      state.page = 0;
      
      // Update UI active chip
      document.querySelectorAll(".category-chip").forEach(c => c.classList.remove("active"));
      chip.classList.add("active");
      
      fetchProducts();
    }
  });
  
  // Searching
  const searchInput = document.getElementById("search-input");
  let searchTimeout;
  searchInput.addEventListener("input", (e) => {
    clearTimeout(searchTimeout);
    searchTimeout = setTimeout(() => {
      state.searchQuery = e.target.value;
      state.page = 0;
      fetchProducts();
    }, 400);
  });
  
  // Modals close button
  document.querySelectorAll(".modal-close").forEach(btn => {
    btn.addEventListener("click", () => {
      const modal = btn.closest(".modal-overlay");
      if (modal) hideModal(modal.id);
    });
  });
  
  // Auth Form Switches
  document.getElementById("to-register").onclick = () => {
    hideModal("login-modal");
    showModal("register-modal");
  };
  document.getElementById("to-login").onclick = () => {
    hideModal("register-modal");
    showModal("login-modal");
  };
  
  // Auth Forms submission
  document.getElementById("login-form").onsubmit = (e) => {
    e.preventDefault();
    const u = document.getElementById("login-username").value;
    const p = document.getElementById("login-password").value;
    login(u, p);
  };
  
  document.getElementById("register-form").onsubmit = (e) => {
    e.preventDefault();
    const u = document.getElementById("reg-username").value;
    const em = document.getElementById("reg-email").value;
    const p = document.getElementById("reg-password").value;
    const fn = document.getElementById("reg-first-name").value;
    const ln = document.getElementById("reg-last-name").value;
    const ph = document.getElementById("reg-phone").value;
    
    register({
      username: u,
      email: em,
      password: p,
      firstName: fn,
      lastName: ln,
      phone: ph,
      roles: ["customer"]
    });
  };
}

async function fetchUserProfile() {
  if (!state.token) return;
  try {
    const userProfile = await apiCall("/users/profile", "GET", null, true);
    
    document.getElementById("profile-username").value = userProfile.username || "";
    document.getElementById("profile-email").value = userProfile.email || "";
    document.getElementById("profile-first-name").value = userProfile.firstName || "";
    document.getElementById("profile-last-name").value = userProfile.lastName || "";
    document.getElementById("profile-phone").value = userProfile.phone || "";
    document.getElementById("profile-avatar-url").value = userProfile.profilePictureUrl || "";
    
    if (userProfile.profilePictureUrl) {
      document.getElementById("profile-avatar").src = userProfile.profilePictureUrl;
    } else {
      document.getElementById("profile-avatar").src = "https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?w=150";
    }
  } catch (err) {}
}

async function saveUserProfile() {
  const fn = document.getElementById("profile-first-name").value;
  const ln = document.getElementById("profile-last-name").value;
  const ph = document.getElementById("profile-phone").value;
  const pic = document.getElementById("profile-avatar-url").value;
  
  try {
    await apiCall("/users/profile", "PUT", {
      firstName: fn,
      lastName: ln,
      phone: ph,
      profilePictureUrl: pic
    }, true);
    
    showToast("Profile details updated successfully!");
    fetchUserProfile();
  } catch (err) {}
}

async function deactivateUserProfile() {
  if (!confirm("WARNING: Are you absolutely sure you want to deactivate and delete your account? This is irreversible.")) return;
  try {
    await apiCall("/users/profile", "DELETE", null, true);
    showToast("Your account has been deleted.");
    logout();
  } catch (err) {}
}

