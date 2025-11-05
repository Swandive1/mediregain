// Header functionality
function initializeHeader() {
    // --- DOM Elements ---
    const headerMenuButton = document.getElementById('headerMenuButton');
    
    // Desktop Menu
    const desktopMenuOverlay = document.getElementById('desktopMenuOverlay');
    const desktopMenuBackdrop = document.getElementById('desktopMenuBackdrop');
    
    // Mobile Menu
    const mobileMenuContainer = document.getElementById('mobileMenuContainer');
    const mobileMenuCloseBtn = document.getElementById('mobileMenuCloseBtn');
    const mobileMenuBackdrop = document.getElementById('mobileMenuBackdrop');
    
    // --- Logic ---
    const isMobile = () => window.innerWidth <= 768;

    function toggleDesktopMenu() {
        const isMenuOpen = desktopMenuOverlay.classList.contains('show');
        desktopMenuOverlay.classList.toggle('show', !isMenuOpen);
        desktopMenuBackdrop.classList.toggle('show', !isMenuOpen);
        headerMenuButton.classList.toggle('open', !isMenuOpen);
        
        // Position backdrop below header
        if (!isMenuOpen) {
            const header = document.querySelector('.header');
            if (header && desktopMenuBackdrop) {
                const headerHeight = header.offsetHeight;
                desktopMenuBackdrop.style.top = headerHeight + 'px';
            }
        }
    }

    function openMobileMenu() {
        mobileMenuContainer.classList.add('open');
        document.body.classList.add('menu-open');
    }

    function closeMobileMenu() {
        mobileMenuContainer.classList.remove('open');
        document.body.classList.remove('menu-open');
    }

    // --- Event Listeners ---
    if (headerMenuButton) {
        headerMenuButton.addEventListener('click', () => {
            if (isMobile()) {
                openMobileMenu();
            } else {
                toggleDesktopMenu();
            }
        });
    }

    // Listeners to close the mobile menu
    if (mobileMenuCloseBtn) {
        mobileMenuCloseBtn.addEventListener('click', closeMobileMenu);
    }

    if (mobileMenuBackdrop) {
        mobileMenuBackdrop.addEventListener('click', closeMobileMenu);
    }

    // Close mobile menu when clicking outside
    document.addEventListener('click', (e) => {
        if (mobileMenuContainer && mobileMenuContainer.classList.contains('open')) {
            // Check if click is outside the mobile menu panel (not the backdrop)
            const mobileMenuPanel = mobileMenuContainer.querySelector('.mobile-menu-panel');
            if (mobileMenuPanel && !mobileMenuPanel.contains(e.target) && !headerMenuButton.contains(e.target)) {
                closeMobileMenu();
            }
        }
    });

    // Close desktop menu when clicking backdrop
    if (desktopMenuBackdrop) {
        desktopMenuBackdrop.addEventListener('click', toggleDesktopMenu);
    }

    // Close desktop menu when clicking outside
    document.addEventListener('click', (e) => {
        if (desktopMenuOverlay && desktopMenuOverlay.classList.contains('show')) {
            // Check if click is outside the desktop menu overlay
            if (!desktopMenuOverlay.contains(e.target) && !headerMenuButton.contains(e.target)) {
                toggleDesktopMenu();
            }
        }
    });

    // Initialize search functionality with a small delay to ensure DOM is ready
    setTimeout(() => {
        initializeSearch();
    }, 100);
    
    // Initialize cart menu functionality
    initializeCartMenu();
    
    // Initialize profile dropdown functionality
    initializeProfileDropdown();
}

// Search functionality
function initializeSearch() {
    const searchInput = document.querySelector('.search-input');
    const clearButton = document.querySelector('.clear-button');
    const resultsDropdown = document.querySelector('.results-dropdown');

    if (!searchInput || !clearButton || !resultsDropdown) {
        return;
    }

    // Sample data for search
    const products = [
        { name: "Alvedon film-coated tablet 500 mg 20 tablets", category: "Pain Relief", price: "$3.20", emoji: "💊", expiry: "12/31/2025", supplier: "123456 - AstraZeneca AB" },
        { name: "Alvedon Novum Film-coated tablet 500mg Blister, 20 tablets", category: "Pain Relief", price: "$4.80", emoji: "💊", expiry: "11/15/2025", supplier: "123456 - AstraZeneca AB" },
        { name: "Alvedon Oral suspension 24mg/ml Bottle, 100ml", category: "Pain Relief", price: "$5.20", emoji: "🧴", expiry: "10/20/2025", supplier: "123456 - AstraZeneca AB" },
        { name: "Alvedon suppository 125 mg 10 tablets", category: "Pain Relief", price: "$4.20", emoji: "💊", expiry: "09/30/2025", supplier: "123456 - AstraZeneca AB" },
        { name: "Alvedon for children oral suspension", category: "Pediatric Care", price: "$3.80", emoji: "🧴", expiry: "08/15/2025", supplier: "123456 - AstraZeneca AB" },
        { name: "Alvedon Extra tablet 500mg", category: "Pain Relief", price: "$5.50", emoji: "💊", expiry: "07/25/2025", supplier: "123456 - AstraZeneca AB" },
        { name: "Andningssystem", category: "Respiratory", price: "$45.99", emoji: "🫁", expiry: "8/30/2025", supplier: "287528 - Hsiner Co., LTD." },
        { name: "Andningssystem", category: "Respiratory", price: "$52.50", emoji: "🫁", expiry: "11/30/2025", supplier: "287528 - Hsiner Co., LTD." },
        { name: "Skumförband med silikon", category: "Wound Care", price: "$28.75", emoji: "🩹", expiry: "8/14/2025", supplier: "100070 - Shanghai Iso Medical Products Co. Ltd" },
        { name: "Förkläde", category: "Protective Equipment", price: "$15.25", emoji: "👕", expiry: "6/21/2025", supplier: "380745 - Crown Name (WH) United Co.,Ltd" },
        { name: "Matningsset förlängt ENFit", category: "Feeding", price: "$32.50", emoji: "🍼", expiry: "8/21/2025", supplier: "380910 - Shin-Etsu Polymer Europe B.V." },
        { name: "Matningsset förlängt ENFit", category: "Feeding", price: "$28.75", emoji: "🍼", expiry: "8/14/2025", supplier: "380910 - Shin-Etsu Polymer Europe B.V." },
        { name: "Matningsset förlängt ENFit", category: "Feeding", price: "$31.25", emoji: "🍼", expiry: "7/31/2025", supplier: "380910 - Shin-Etsu Polymer Europe B.V." }
    ];

    const categories = [
        "Respiratory",
        "Wound Care", 
        "Protective Equipment",
        "Feeding",
        "Surgical",
        "Diagnostic"
    ];

    const brands = [
        "Hsiner Co., LTD.",
        "Shanghai Iso Medical Products Co. Ltd",
        "Crown Name (WH) United Co.,Ltd",
        "Shin-Etsu Polymer Europe B.V."
    ];

    // Search functionality
    function performSearch(query) {
        if (!query.trim()) {
            hideResults();
            return;
        }

        const filteredProducts = products.filter(product => 
            product.name.toLowerCase().includes(query.toLowerCase()) ||
            product.category.toLowerCase().includes(query.toLowerCase()) ||
            (product.supplier && product.supplier.toLowerCase().includes(query.toLowerCase()))
        );

        const filteredCategories = categories.filter(category =>
            category.toLowerCase().includes(query.toLowerCase())
        );

        const filteredBrands = brands.filter(brand =>
            brand.toLowerCase().includes(query.toLowerCase())
        );

        displayResults(filteredProducts, filteredCategories, filteredBrands);
    }

    function displayResults(products, categories, brands) {
        // Check if there are any results at all
        const hasAnyResults = products.length > 0 || categories.length > 0 || brands.length > 0;

        if (!hasAnyResults) {
            // Show only "no results" message
            resultsDropdown.innerHTML = '<div class="no-results">No products found</div>';
            showResults();
            return;
        }

        // Check if mobile or desktop
        if (window.innerWidth <= 768) {
            // Mobile: Use unified list
            resultsDropdown.innerHTML = `
                <div class="header-menu-unified-results-list"></div>
                <button class="header-menu-show-all-button">
                    Show all results
                    <svg class="header-menu-show-all-icon" xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path stroke="none" d="M0 0h24v24H0z" fill="none"/>
                        <path d="M9 6l6 6l-6 6" />
                    </svg>
                </button>
            `;

            const unifiedList = resultsDropdown.querySelector('.header-menu-unified-results-list');

            // Display categories first
            if (categories.length > 0) {
                categories.forEach(category => {
                    const categoryElement = document.createElement('div');
                    categoryElement.className = 'header-menu-unified-result-item';
                    categoryElement.innerHTML = `
                        <div class="header-menu-result-icon">
                            <img src="img/placeholders/placeholder2.jpg" alt="${category}">
                        </div>
                        <div class="header-menu-result-content">
                            <div class="header-menu-result-name">${category}</div>
                            <div class="header-menu-result-type">(Category)</div>
                        </div>
                    `;
                    unifiedList.appendChild(categoryElement);
                });
            }

            // Display brands
            if (brands.length > 0) {
                brands.forEach(brand => {
                    const brandElement = document.createElement('div');
                    brandElement.className = 'header-menu-unified-result-item';
                    brandElement.innerHTML = `
                        <div class="header-menu-result-icon">
                            <img src="img/placeholders/placeholder1.jpg" alt="${brand}">
                        </div>
                        <div class="header-menu-result-content">
                            <div class="header-menu-result-name">${brand}</div>
                            <div class="header-menu-result-type">(Brand)</div>
                        </div>
                    `;
                    unifiedList.appendChild(brandElement);
                });
            }

            // Display products
            if (products.length > 0) {
                products.forEach((product, index) => {
                    const placeholderImages = [
                        'img/placeholders/placeholder1.jpg',
                        'img/placeholders/placeholder2.jpg', 
                        'img/placeholders/placeholder3.jpg',
                        'img/placeholders/placeholder4.jpg'
                    ];
                    const imageIndex = index % placeholderImages.length;
                    
                    const productElement = document.createElement('div');
                    productElement.className = 'header-menu-unified-result-item';
                    productElement.innerHTML = `
                        <div class="header-menu-result-icon">
                            <img src="${placeholderImages[imageIndex]}" alt="${product.name}">
                        </div>
                        <div class="header-menu-result-content">
                            <div class="header-menu-result-name">${product.name}</div>
                            ${product.expiry ? `<div class="header-menu-result-expiry">Expires: ${product.expiry}</div>` : `<div class="header-menu-result-price">${product.price}</div>`}
                            ${product.supplier ? `<div class="header-menu-result-supplier">${product.supplier}</div>` : `<div class="header-menu-result-category">${product.category}</div>`}
                        </div>
                    `;
                    unifiedList.appendChild(productElement);
                });
            }
        } else {
            // Desktop: Use 2-column layout
            resultsDropdown.innerHTML = `
                <div class="header-menu-results-content">
                    <div class="header-menu-products-section">
                        <h3>Products</h3>
                        <div class="header-menu-products-list"></div>
                    </div>
                    <div class="header-menu-categories-section">
                        <div class="header-menu-categories-group">
                            <h3>Categories</h3>
                            <div class="header-menu-categories-list"></div>
                        </div>
                        <div class="header-menu-brands-group" style="margin-top: 24px;">
                            <h3>Brands</h3>
                            <div class="header-menu-brands-list"></div>
                        </div>
                    </div>
                </div>
                <button class="header-menu-show-all-button">
                    Show all results
                    <svg class="header-menu-show-all-icon" xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <path stroke="none" d="M0 0h24v24H0z" fill="none"/>
                        <path d="M9 6l6 6l-6 6" />
                    </svg>
                </button>
            `;

            const productsList = resultsDropdown.querySelector('.header-menu-products-list');
            const categoriesList = resultsDropdown.querySelector('.header-menu-categories-list');
            const brandsList = resultsDropdown.querySelector('.header-menu-brands-list');

            // Display products
            if (products.length > 0) {
                products.forEach((product, index) => {
                    const placeholderImages = [
                        'img/placeholders/placeholder1.jpg',
                        'img/placeholders/placeholder2.jpg', 
                        'img/placeholders/placeholder3.jpg',
                        'img/placeholders/placeholder4.jpg'
                    ];
                    const imageIndex = index % placeholderImages.length;
                    
                    const productElement = document.createElement('div');
                    productElement.className = 'header-menu-item';
                    productElement.innerHTML = `
                        <div class="header-menu-image">
                            <img src="${placeholderImages[imageIndex]}" alt="${product.name}">
                        </div>
                        <div class="header-menu-info">
                            <div class="header-menu-name">${product.name}</div>
                            <div class="header-menu-expiry">Expires: ${product.expiry}</div>
                            <div class="header-menu-supplier">${product.supplier}</div>
                        </div>
                    `;
                    productsList.appendChild(productElement);
                });
            } else {
                productsList.innerHTML = '<div class="no-results">No products found</div>';
            }

            // Display categories
            if (categories.length > 0) {
                categories.forEach(category => {
                    const categoryElement = document.createElement('div');
                    categoryElement.className = 'header-menu-item';
                    categoryElement.innerHTML = `
                        <div class="header-menu-image">
                            <img src="img/placeholders/placeholder2.jpg" alt="${category}">
                        </div>
                        <div class="header-menu-info">
                            <div class="header-menu-name">${category}</div>
                            <div class="header-menu-category">Category</div>
                        </div>
                    `;
                    categoriesList.appendChild(categoryElement);
                });
            }

            // Display brands
            if (brands.length > 0) {
                brands.forEach(brand => {
                    const brandElement = document.createElement('div');
                    brandElement.className = 'header-menu-item';
                    brandElement.innerHTML = `
                        <div class="header-menu-image">
                            <img src="img/placeholders/placeholder1.jpg" alt="${brand}">
                        </div>
                        <div class="header-menu-info">
                            <div class="header-menu-name">${brand}</div>
                            <div class="header-menu-category">Brand</div>
                        </div>
                    `;
                    brandsList.appendChild(brandElement);
                });
            }
        }

        showResults();
    }

    function showResults() {
        resultsDropdown.classList.add('show');
    }

    function hideResults() {
        resultsDropdown.classList.remove('show');
    }

    // Event listeners
    searchInput.addEventListener('input', (e) => {
        const query = e.target.value;
        
        if (query.length > 0) {
            clearButton.classList.add('show');
            performSearch(query);
        } else {
            clearButton.classList.remove('show');
            hideResults();
        }
    });

    clearButton.addEventListener('click', () => {
        searchInput.value = '';
        clearButton.classList.remove('show');
        hideResults();
        searchInput.focus();
    });

    document.addEventListener('click', (e) => {
        if (!e.target.closest('.search-container')) {
            hideResults();
        }
    });
}

// Cart Menu functionality
function initializeCartMenu() {
    const cartItem = document.querySelector('.cart-item');
    const cartMenuContainer = document.getElementById('cartMenuContainer');
    const cartMenuCloseBtn = document.getElementById('cartMenuCloseBtn');
    const cartMenuBackdrop = document.getElementById('cartMenuBackdrop');

    function openCartMenu() {
        cartMenuContainer.classList.add('open');
        document.body.classList.add('cart-menu-open');
    }

    function closeCartMenu() {
        cartMenuContainer.classList.remove('open');
        document.body.classList.remove('cart-menu-open');
    }

    // Event listeners
    if (cartItem) {
        cartItem.addEventListener('click', (e) => {
            e.preventDefault();
            openCartMenu();
        });
    }

    if (cartMenuCloseBtn) {
        cartMenuCloseBtn.addEventListener('click', closeCartMenu);
    }

    if (cartMenuBackdrop) {
        cartMenuBackdrop.addEventListener('click', closeCartMenu);
    }

    // Close cart menu when clicking outside
    document.addEventListener('click', (e) => {
        if (cartMenuContainer && cartMenuContainer.classList.contains('open')) {
            // Check if click is outside the cart menu panel
            const cartMenuPanel = cartMenuContainer.querySelector('.cart-menu-panel');
            if (cartMenuPanel && !cartMenuPanel.contains(e.target) && !cartItem.contains(e.target)) {
                closeCartMenu();
            }
        }
    });

    // Close cart menu on escape key
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && cartMenuContainer && cartMenuContainer.classList.contains('open')) {
            closeCartMenu();
        }
    });

    // Initialize quantity selector functionality
    initializeQuantitySelector();
    
        // Initialize note functionality
        initializeNoteFunctionality();

        // Initialize checkout menu functionality
        initializeCheckoutMenu();
    }

// Quantity Selector functionality
function initializeQuantitySelector() {
    const quantityButtons = document.querySelectorAll('.quantity-btn');
    
    quantityButtons.forEach(button => {
        button.addEventListener('click', (e) => {
            e.preventDefault();
            e.stopPropagation();
            
            const isPlus = button.classList.contains('plus');
            const isMinus = button.classList.contains('minus');
            const quantitySpan = button.parentElement.querySelector('.quantity');
            
            if (!quantitySpan) return;
            
            let currentQuantity = parseInt(quantitySpan.textContent) || 1;
            
            if (isPlus) {
                currentQuantity += 1;
            } else if (isMinus && currentQuantity > 1) {
                currentQuantity -= 1;
            }
            
            quantitySpan.textContent = currentQuantity;
            
            // Update cart badge
            updateCartBadge(currentQuantity);
        });
    });
}

// Update cart badge with new quantity
function updateCartBadge(quantity) {
    const cartBadge = document.querySelector('.cart-badge');
    if (cartBadge) {
        cartBadge.textContent = quantity;
    }
}

// Note functionality
function initializeNoteFunctionality() {
    const addNoteLinks = document.querySelectorAll('.add-note');
    
    addNoteLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            e.stopPropagation();
            
            const cartItem = link.closest('.cart-menu-item');
            const noteSection = cartItem.querySelector('.note-section');
            
            if (noteSection) {
                const isVisible = noteSection.style.display !== 'none';
                
                if (isVisible) {
                    // Hide the note section
                    noteSection.style.display = 'none';
                    link.textContent = '+ Lägg till notering';
                } else {
                    // Show the note section
                    noteSection.style.display = 'block';
                    link.textContent = '- Dölj notering';
                    
                    // Focus on the textarea
                    const textarea = noteSection.querySelector('.note-input');
                    if (textarea) {
                        setTimeout(() => textarea.focus(), 100);
                    }
                }
            }
        });
    });
}

// Checkout Menu functionality
function initializeCheckoutMenu() {
    // Only target buttons that should open the checkout menu, not the cart menu checkout button
    const checkoutButtons = document.querySelectorAll('.checkout-button:not(.cart-menu-footer .checkout-btn)');
    const checkoutMenuContainer = document.getElementById('checkoutMenuContainer');
    const checkoutMenuCloseBtn = document.getElementById('checkoutMenuCloseBtn');
    const checkoutMenuBackdrop = document.getElementById('checkoutMenuBackdrop');

    function openCheckoutMenu() {
        checkoutMenuContainer.classList.add('open');
        document.body.classList.add('checkout-menu-open');
    }

    function closeCheckoutMenu() {
        checkoutMenuContainer.classList.remove('open');
        document.body.classList.remove('checkout-menu-open');
    }

    // Event listeners for checkout buttons
    checkoutButtons.forEach(button => {
        button.addEventListener('click', (e) => {
            // Don't prevent default for login or register links - let them navigate
            if (button.href && (button.href.includes('login.html') || button.href.includes('signup-register.html'))) {
                closeCheckoutMenu();
                return; // Let the link navigate naturally
            }
            e.preventDefault();
            openCheckoutMenu();
        });
    });

    // Close button
    if (checkoutMenuCloseBtn) {
        checkoutMenuCloseBtn.addEventListener('click', closeCheckoutMenu);
    }

    // Backdrop click
    if (checkoutMenuBackdrop) {
        checkoutMenuBackdrop.addEventListener('click', closeCheckoutMenu);
    }

    // Close on escape key
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && checkoutMenuContainer && checkoutMenuContainer.classList.contains('open')) {
            closeCheckoutMenu();
        }
    });

    // Close when clicking outside
    document.addEventListener('click', (e) => {
        if (checkoutMenuContainer && checkoutMenuContainer.classList.contains('open')) {
            const checkoutMenuPanel = checkoutMenuContainer.querySelector('.checkout-menu-panel');
            if (checkoutMenuPanel && !checkoutMenuPanel.contains(e.target)) {
                // Check if click is not on any checkout button
                const isCheckoutButton = Array.from(checkoutButtons).some(btn => btn.contains(e.target));
                if (!isCheckoutButton) {
                    closeCheckoutMenu();
                }
            }
        }
    });
}

// Profile Dropdown functionality
function initializeProfileDropdown() {
    const profileButton = document.getElementById('profileButton');
    const profileDropdown = document.getElementById('profileDropdown');
    
    if (profileButton && profileDropdown) {
        profileButton.addEventListener('click', function(e) {
            e.preventDefault();
            e.stopPropagation();
            
            profileDropdown.classList.add('show');
            profileDropdown.style.display = 'block';
        });
        
        document.addEventListener('click', function(e) {
            if (!profileButton.contains(e.target) && !profileDropdown.contains(e.target)) {
                profileDropdown.classList.remove('show');
                profileDropdown.style.display = 'none';
            }
        });
        
        document.addEventListener('keydown', function(e) {
            if (e.key === 'Escape') {
                profileDropdown.classList.remove('show');
                profileDropdown.style.display = 'none';
            }
        });
    }
}

const cartButton = document.querySelector('.cart-button');

cartButton.addEventListener('click', function () {
    if (!this.classList.contains('clicked')) {
        this.classList.add('clicked');

        setTimeout(() => {
            this.classList.remove('clicked');
            this.classList.add('resetting');

            setTimeout(() => {
                this.classList.remove('resetting');
            }, 800); // Duration of reset animation
        }, 2500); // 1.5s animation + 1s delay
    }
});
