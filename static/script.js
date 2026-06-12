document.addEventListener('DOMContentLoaded', () => {
    // --- State ---
    let menuData = {};
    let cart = [];
    let activeCategory = 'Pizzas';
    let searchQuery = '';

    // --- DOM Elements ---
    const menuContainer = document.getElementById('menu-container');
    const filterBtns = document.querySelectorAll('.filter-btn');
    const cartBtn = document.getElementById('cart-btn');
    const cartOverlay = document.getElementById('cart-overlay');
    const closeCartBtn = document.getElementById('close-cart');
    const cartCount = document.getElementById('cart-count');
    const cartItemsContainer = document.getElementById('cart-items-container');
    const cartTotalAmount = document.getElementById('cart-total-amount');
    const checkoutBtn = document.getElementById('checkout-btn');
    const contactForm = document.getElementById('contact-form');
    const themeToggleBtn = document.getElementById('theme-toggle');
    const menuSearchInput = document.getElementById('menu-search');
    const searchClearBtn = document.getElementById('search-clear-btn');
    const navbarEl = document.querySelector('nav.navbar');
    const slides = document.querySelectorAll('.slide');

    // --- Initialization ---
    if (menuContainer) {
        fetchMenu();
    }
    const atmoTrack = document.getElementById('atmosphere-track');
    if (atmoTrack) {
        initAtmosphereSlider();
    }
    if (slides && slides.length > 0) {
        initHeroSlider();
    }

    // Theme Switcher Init
    const savedTheme = localStorage.getItem('theme') || 'dark';
    if (savedTheme === 'light') {
        document.documentElement.classList.add('light-mode');
        updateThemeToggleIcon('light');
    } else {
        document.documentElement.classList.remove('light-mode');
        updateThemeToggleIcon('dark');
    }

    // Sticky Navbar Scroll Resize
    if (navbarEl) {
        window.addEventListener('scroll', () => {
            if (window.scrollY > 50) {
                navbarEl.classList.add('scrolled');
            } else {
                navbarEl.classList.remove('scrolled');
            }
        });
        if (window.scrollY > 50) {
            navbarEl.classList.add('scrolled');
        }
    }

    // --- Event Listeners ---

    // Theme Toggle click listener
    if (themeToggleBtn) {
        themeToggleBtn.addEventListener('click', () => {
            const isLight = document.documentElement.classList.toggle('light-mode');
            const newTheme = isLight ? 'light' : 'dark';
            localStorage.setItem('theme', newTheme);
            updateThemeToggleIcon(newTheme);
        });
    }

    function updateThemeToggleIcon(theme) {
        if (!themeToggleBtn) return;
        if (theme === 'light') {
            themeToggleBtn.innerHTML = `
                <svg class="theme-toggle-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"></path>
                </svg>
            `;
        } else {
            themeToggleBtn.innerHTML = `
                <svg class="theme-toggle-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                    <circle cx="12" cy="12" r="4"></circle>
                    <path d="M12 2v2"></path>
                    <path d="M12 20v2"></path>
                    <path d="m4.93 4.93 1.41 1.41"></path>
                    <path d="m17.66 17.66 1.41 1.41"></path>
                    <path d="M2 12h2"></path>
                    <path d="M20 12h2"></path>
                    <path d="m6.34 17.66-1.41 1.41"></path>
                    <path d="m19.07 4.93-1.41 1.41"></path>
                </svg>
            `;
        }
    }

    // Filter Buttons
    if (filterBtns && filterBtns.length > 0) {
        filterBtns.forEach(btn => {
            btn.addEventListener('click', (e) => {
                // Remove active class from all
                filterBtns.forEach(b => b.classList.remove('active'));
                // Add active class to clicked
                e.target.classList.add('active');

                activeCategory = e.target.getAttribute('data-filter');
                renderMenu(activeCategory);
            });
        });
    }

    // Menu search listener
    if (menuSearchInput) {
        menuSearchInput.addEventListener('input', (e) => {
            searchQuery = e.target.value.trim();
            if (searchQuery) {
                if (searchClearBtn) searchClearBtn.style.display = 'block';
            } else {
                if (searchClearBtn) searchClearBtn.style.display = 'none';
            }
            renderMenu(activeCategory);
        });
    }

    if (searchClearBtn) {
        searchClearBtn.addEventListener('click', () => {
            if (menuSearchInput) menuSearchInput.value = '';
            searchQuery = '';
            searchClearBtn.style.display = 'none';
            renderMenu(activeCategory);
        });
    }

    // Cart Overlay Toggle
    if (cartBtn && cartOverlay) {
        cartBtn.addEventListener('click', () => {
            cartOverlay.classList.add('active');
        });
    }

    if (closeCartBtn && cartOverlay) {
        closeCartBtn.addEventListener('click', () => {
            cartOverlay.classList.remove('active');
        });
    }

    // Close cart when clicking outside modal
    if (cartOverlay) {
        cartOverlay.addEventListener('click', (e) => {
            if (e.target === cartOverlay) {
                cartOverlay.classList.remove('active');
            }
        });
    }

    // Checkout
    if (checkoutBtn) {
        checkoutBtn.addEventListener('click', handleCheckout);
    }

    // Contact Form
    if (contactForm) {
        contactForm.addEventListener('submit', handleContactSubmit);
    }

    // --- Functions ---

    // Hero Slider Background Cycle
    function initHeroSlider() {
        if (slides.length === 0) return;
        let currentSlide = 0;

        setInterval(() => {
            slides[currentSlide].classList.remove('active');
            currentSlide = (currentSlide + 1) % slides.length;
            slides[currentSlide].classList.add('active');
        }, 3000); // Cycle background images every 3 seconds
    }

    // Fetch Menu from API
    async function fetchMenu() {
        try {
            const response = await fetch('/api/menu');
            const result = await response.json();

            if (result.status === 'success') {
                menuData = result.data;
                // Initially render Pizzas
                renderMenu('Pizzas');
            } else {
                if (menuContainer) menuContainer.innerHTML = `<p class="error">Failed to load menu: ${result.message}</p>`;
            }
        } catch (error) {
            if (menuContainer) menuContainer.innerHTML = `<p class="error">Error connecting to server. Please try again later.</p>`;
            console.error('Error fetching menu:', error);
        }
    }

    function isImageUrl(url) {
        if (!url) return false;
        if (url.startsWith('data:image/')) return true;
        if (url.includes('loremflickr.com') || url.includes('unsplash.com') || url.includes('picsum.photos') || url.includes('images.unsplash.com')) return true;
        return /\.(jpg|jpeg|png|webp|avif|gif|svg|bmp)(?:\?.*)?$/i.test(url);
    }

    // Render Menu Items based on Category
    function renderMenu(category) {
        if (!menuContainer || !menuData[category]) return;
        
        menuContainer.innerHTML = '';
        let items = menuData[category];

        // Apply search query filter
        if (searchQuery) {
            items = items.filter(item => item.name.toLowerCase().includes(searchQuery.toLowerCase()));
        }

        if (items.length === 0) {
            menuContainer.innerHTML = `<div class="loader">No items match "${searchQuery}" in ${category}.</div>`;
            return;
        }

        items.forEach(item => {
            const card = document.createElement('div');
            card.className = 'menu-item';
            
            let priceHTML = '';
            
            // Handle different price structures (multiple sizes vs single price)
            if (item.prices) {
                // It's a pizza or item with sizes
                for (const [size, price] of Object.entries(item.prices)) {
                    priceHTML += `
                        <label class="price-radio">
                            <input type="radio" name="size-${item.id}" value='{"size":"${size}", "price":${price}}' ${size === 'Medium' || size === 'Regular' ? 'checked' : ''}>
                            ${size} - Rs. ${price}
                        </label>
                    `;
                }
            } else {
                // Single price item
                priceHTML = `
                    <div class="price-options">
                        <strong>Rs. ${item.price}</strong>
                        <input type="hidden" name="size-${item.id}" value='{"size":"Regular", "price":${item.price}}'>
                    </div>
                `;
            }

            const isWebpage = item.image_url && !isImageUrl(item.image_url);
            
            let categoryTag = 'pizza';
            if (category === 'Rice_and_Noodles') {
                categoryTag = 'friedrice';
            } else if (category === 'Local_Favorites') {
                categoryTag = 'kottu';
            } else if (category === 'Soups_and_Sides') {
                categoryTag = 'soup';
            } else if (category === 'Drinks_and_Desserts') {
                categoryTag = 'beverage';
            }
            
            const displayImageUrl = '/static/images/foodes 3.webp';

            let imageHTML = '';
            if (displayImageUrl) {
                if (isWebpage) {
                    imageHTML = `
                        <a href="${item.image_url}" target="_blank" class="menu-item-image-link" title="Visit Page: ${item.name}">
                            <img src="${displayImageUrl}" alt="${item.name}" class="menu-item-image" loading="lazy">
                            <span class="external-link-badge"><i class="fa-solid fa-arrow-up-right-from-square"></i> Visit Page</span>
                        </a>
                    `;
                } else {
                    imageHTML = `<img src="${displayImageUrl}" alt="${item.name}" class="menu-item-image" loading="lazy">`;
                }
            }

            let titleHTML = `<h3>${item.name}</h3>`;
            if (isWebpage) {
                titleHTML = `
                    <h3>
                        <a href="${item.image_url}" target="_blank" class="menu-item-title-link" title="Visit Page: ${item.name}">
                            ${item.name} <i class="fa-solid fa-arrow-up-right-from-square title-link-icon"></i>
                        </a>
                    </h3>
                `;
            }

            card.innerHTML = `
                ${imageHTML}
                <div class="menu-item-header">
                    ${titleHTML}
                </div>
                ${item.description ? `<p>${item.description}</p>` : '<p></p>'}
                <div class="price-options">
                    ${priceHTML}
                </div>
                <button class="add-to-cart-btn" data-id="${item.id}" data-name="${item.name}">
                    <i class="fa-solid fa-plus"></i> Add to Order
                </button>
            `;

            menuContainer.appendChild(card);
        });

        // Add event listeners to new Add to Cart buttons
        document.querySelectorAll('.add-to-cart-btn').forEach(btn => {
            btn.addEventListener('click', handleAddToCart);
        });
    }

    function handleAddToCart(e) {
        const btn = e.currentTarget;
        const id = btn.getAttribute('data-id');
        const name = btn.getAttribute('data-name');

        // Find selected size/price
        const sizeInput = document.querySelector(`input[name="size-${id}"]:checked`) || document.querySelector(`input[name="size-${id}"]`);

        if (!sizeInput) return;

        const { size, price } = JSON.parse(sizeInput.value);

        // Check if already in cart
        const existingItemIndex = cart.findIndex(item => item.id === id && item.size === size);

        if (existingItemIndex > -1) {
            cart[existingItemIndex].quantity += 1;
        } else {
            cart.push({ id, name, size, price, quantity: 1 });
        }

        updateCartUI();

        // Visual feedback
        btn.innerHTML = '<i class="fa-solid fa-check"></i> Added';
        setTimeout(() => {
            btn.innerHTML = '<i class="fa-solid fa-plus"></i> Add to Order';
        }, 1000);
    }

    function updateCartUI() {
        // Update Count
        const totalItems = cart.reduce((sum, item) => sum + item.quantity, 0);
        cartCount.textContent = totalItems;

        // Update Modal Body
        if (cart.length === 0) {
            cartItemsContainer.innerHTML = '<p class="empty-cart-msg">Your cart is empty.</p>';
            checkoutBtn.disabled = true;
            cartTotalAmount.textContent = 'Rs. 0';
            return;
        }

        checkoutBtn.disabled = false;
        cartItemsContainer.innerHTML = '';
        let total = 0;

        cart.forEach((item, index) => {
            const itemTotal = item.price * item.quantity;
            total += itemTotal;

            const cartItemEl = document.createElement('div');
            cartItemEl.className = 'cart-item';
            cartItemEl.innerHTML = `
                <div class="cart-item-info">
                    <h4>${item.name}</h4>
                    <p>${item.size !== 'Regular' ? item.size + ' | ' : ''}Rs. ${item.price} x ${item.quantity}</p>
                </div>
                <div class="cart-item-actions">
                    <button class="decrease-qty" data-index="${index}"><i class="fa-solid fa-minus"></i></button>
                    <span>${item.quantity}</span>
                    <button class="increase-qty" data-index="${index}"><i class="fa-solid fa-plus"></i></button>
                </div>
            `;
            cartItemsContainer.appendChild(cartItemEl);
        });

        cartTotalAmount.textContent = `Rs. ${total}`;

        // Bind events for qty buttons
        document.querySelectorAll('.increase-qty').forEach(btn => {
            btn.addEventListener('click', (e) => {
                const idx = e.currentTarget.getAttribute('data-index');
                cart[idx].quantity += 1;
                updateCartUI();
            });
        });

        document.querySelectorAll('.decrease-qty').forEach(btn => {
            btn.addEventListener('click', (e) => {
                const idx = e.currentTarget.getAttribute('data-index');
                if (cart[idx].quantity > 1) {
                    cart[idx].quantity -= 1;
                } else {
                    cart.splice(idx, 1); // Remove item if qty becomes 0
                }
                updateCartUI();
            });
        });
    }

    function generatePDFReceipt(orderId, items, total) {
        if (!window.jspdf) {
            console.error("jsPDF library not loaded.");
            return null;
        }

        const { jsPDF } = window.jspdf;
        const doc = new jsPDF();
        let y = 20;

        // Header Box
        doc.setFillColor(18, 20, 29); // Basalt Dark Card Background
        doc.rect(0, 0, 210, 35, 'F');

        doc.setTextColor(255, 75, 43); // Volcanic Coral Red
        doc.setFont("helvetica", "bold");
        doc.setFontSize(22);
        doc.text("STAR PIZZA HOUSE", 15, 24);

        doc.setTextColor(148, 163, 184); // Slate Muted
        doc.setFont("helvetica", "normal");
        doc.setFontSize(9);
        doc.text("Premium Dining & Delivery", 145, 23);

        y = 50;
        doc.setTextColor(9, 10, 15);
        doc.setFont("helvetica", "bold");
        doc.setFontSize(14);
        doc.text("ORDER RECEIPT", 15, y);

        doc.setFont("helvetica", "normal");
        doc.setFontSize(10);
        doc.setTextColor(80, 80, 80);
        y += 10;
        doc.text(`Order ID:  ${orderId}`, 15, y);
        doc.text(`Date:      ${new Date().toLocaleString()}`, 115, y);
        y += 6;
        doc.text(`Address:   No-33, Jaffna Road, Vavuniya, Sri Lanka`, 15, y);

        // Separator
        y += 10;
        doc.setDrawColor(220, 220, 220);
        doc.setLineWidth(0.5);
        doc.line(15, y, 195, y);

        // Table Headers
        y += 10;
        doc.setFont("helvetica", "bold");
        doc.setTextColor(9, 10, 15);
        doc.text("Item Description", 15, y);
        doc.text("Size", 100, y);
        doc.text("Qty", 130, y);
        doc.text("Unit Price", 150, y);
        doc.text("Total", 175, y);

        y += 6;
        doc.line(15, y, 195, y);

        // Table Body
        doc.setFont("helvetica", "normal");
        doc.setTextColor(60, 60, 60);

        items.forEach(item => {
            y += 10;
            if (y > 270) {
                doc.addPage();
                y = 20;
            }

            const subtotal = item.price * item.quantity;
            doc.text(item.name.substring(0, 36), 15, y);
            doc.text(item.size, 100, y);
            doc.text(item.quantity.toString(), 130, y);
            doc.text(`Rs. ${item.price}`, 150, y);
            doc.text(`Rs. ${subtotal}`, 175, y);
        });

        // Separator
        y += 10;
        doc.line(15, y, 195, y);

        // Grand Total
        y += 10;
        doc.setFont("helvetica", "bold");
        doc.setFontSize(12);
        doc.setTextColor(255, 75, 43); // Coral theme color
        doc.text("Grand Total:", 130, y);
        doc.text(`Rs. ${total}`, 175, y);

        // Footer Message
        y += 20;
        if (y > 270) {
            doc.addPage();
            y = 20;
        }
        doc.setFont("helvetica", "italic");
        doc.setFontSize(10);
        doc.setTextColor(120, 120, 120);
        doc.text("Thank you for ordering from Star Pizza House!", 15, y);
        doc.text("Present this receipt to confirm your collection or delivery.", 15, y + 6);

        doc.save(`Star_Pizza_House_Receipt_${orderId}.pdf`);
        return doc;
    }

    async function sendOrderViaEmail(orderId, total, pdfBase64) {
        try {
            const response = await fetch('/api/order', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    order_id: orderId,
                    items: cart,
                    total: total,
                    pdf_base64: pdfBase64
                })
            });
            const result = await response.json();
            return result.status === 'success';
        } catch (error) {
            console.error("Order email network error:", error);
            return false;
        }
    }

    function handleCheckout() {
        const feedbackEl = document.getElementById('order-feedback');
        checkoutBtn.disabled = true;
        checkoutBtn.textContent = 'Processing...';

        const orderId = 'ORD' + Math.floor(10000 + Math.random() * 90000);
        const total = cart.reduce((sum, item) => sum + (item.price * item.quantity), 0);

        try {
            // 1. Generate client-side PDF Receipt
            const doc = generatePDFReceipt(orderId, cart, total);
            if (!doc) {
                throw new Error("Failed to generate PDF document");
            }
            const pdfBase64 = doc.output('datauristring').split(',')[1];

            // 2. Build redirect messages
            let smsText = `Star Pizza House Order ${orderId}\nItems:\n`;
            let emailText = `========================================\n`;
            emailText += `         STAR PIZZA HOUSE ORDER\n`;
            emailText += `========================================\n`;
            emailText += `Order ID:  ${orderId}\n`;
            emailText += `Date:      ${new Date().toLocaleString()}\n`;
            emailText += `Address:   No-33, Jaffna Road, Vavuniya, Sri Lanka\n\n`;
            emailText += `ITEMS ORDERED:\n`;

            cart.forEach(item => {
                const subtotal = item.price * item.quantity;
                smsText += `- ${item.quantity}x ${item.name} (${item.size}) Rs.${subtotal}\n`;
                emailText += `- ${item.quantity}x ${item.name} (${item.size}) - Rs. ${item.price} x ${item.quantity} = Rs. ${subtotal}\n`;
            });
            smsText += `Total: Rs.${total}`;
            emailText += `\n----------------------------------------\n`;
            emailText += `GRAND TOTAL: Rs. ${total}\n`;
            emailText += `========================================\n\n`;
            emailText += `Thank you for your order!`;

            const isMobile = /iPhone|iPad|iPod|Android/i.test(navigator.userAgent) || window.innerWidth <= 768;

            const channelModal = document.getElementById('channel-modal');
            const channelEmailBtn = document.getElementById('channel-email-btn');
            const channelSmsBtn = document.getElementById('channel-sms-btn');
            const closeChannelModalBtn = document.getElementById('close-channel-modal');

            const completeCheckout = (method) => {
                feedbackEl.style.display = 'block';
                feedbackEl.className = 'feedback-msg success';
                feedbackEl.textContent = 'Receipt Downloaded! Completing order...';

                setTimeout(async () => {
                    if (method === 'sms') {
                        const isIOS = /iPad|iPhone|iPod/.test(navigator.userAgent) && !window.MSStream;
                        const smsUrl = `sms:+94715476552${isIOS ? '&' : '?'}body=${encodeURIComponent(smsText)}`;
                        window.location.href = smsUrl;
                    } else {
                        // 1. Send via backend SMTP with attached PDF
                        await sendOrderViaEmail(orderId, total, pdfBase64);

                        // 2. Also navigate desktop users to Gmail compose
                        if (!isMobile) {
                            const recipient = 'heshck@gmail.com';
                            const subject = `New Order - ${orderId}`;
                            const gmailUrl = `https://mail.google.com/mail/?view=cm&fs=1&to=${recipient}&su=${encodeURIComponent(subject)}&body=${encodeURIComponent(emailText)}`;
                            window.open(gmailUrl, '_blank');
                        }
                    }

                    // Reset Cart UI
                    cart = [];
                    updateCartUI();
                    feedbackEl.style.display = 'none';
                    if (channelModal) channelModal.classList.remove('active');
                    checkoutBtn.disabled = false;
                    checkoutBtn.textContent = 'Place Order';
                }, 1200);
            };

            if (channelModal) {
                // Show Selector Modal for both Desktop and Mobile
                channelModal.classList.add('active');

                // Cleanup previous listeners if any to prevent stacking
                const newEmailBtn = channelEmailBtn.cloneNode(true);
                const newSmsBtn = channelSmsBtn.cloneNode(true);
                const newCloseBtn = closeChannelModalBtn.cloneNode(true);
                
                channelEmailBtn.parentNode.replaceChild(newEmailBtn, channelEmailBtn);
                channelSmsBtn.parentNode.replaceChild(newSmsBtn, channelSmsBtn);
                closeChannelModalBtn.parentNode.replaceChild(newCloseBtn, closeChannelModalBtn);

                newEmailBtn.addEventListener('click', () => {
                    completeCheckout('email');
                });

                newSmsBtn.addEventListener('click', () => {
                    completeCheckout('sms');
                });

                const closeModal = () => {
                    channelModal.classList.remove('active');
                    checkoutBtn.disabled = false;
                    checkoutBtn.textContent = 'Place Order';
                };

                newCloseBtn.addEventListener('click', closeModal);
                channelModal.addEventListener('click', (e) => {
                    if (e.target === channelModal) {
                        closeModal();
                    }
                });
            } else {
                // Fallback: Auto-email via backend
                completeCheckout('email');
            }

        } catch (error) {
            console.error("Checkout failed:", error);
            feedbackEl.style.display = 'block';
            feedbackEl.className = 'feedback-msg error';
            feedbackEl.textContent = 'Checkout failed. Please try again.';
            checkoutBtn.disabled = false;
            checkoutBtn.textContent = 'Place Order';
        }
    }

    function handleContactSubmit(e) {
        e.preventDefault();

        const name = document.getElementById('name').value;
        const message = document.getElementById('message').value;
        const feedbackEl = document.getElementById('contact-feedback');
        const submitBtn = contactForm.querySelector('button[type="submit"]');

        submitBtn.disabled = true;
        submitBtn.textContent = 'Redirecting...';

        const isMobile = /iPhone|iPad|iPod|Android/i.test(navigator.userAgent) || window.innerWidth <= 768;
        const recipient = 'heshck@gmail.com';
        const subject = `Contact from ${name}`;
        const body = message;

        const mailtoUrl = `mailto:${recipient}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
        const gmailUrl = `https://mail.google.com/mail/?view=cm&fs=1&to=${recipient}&su=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;

        feedbackEl.style.display = 'block';
        feedbackEl.className = 'feedback-msg success';
        feedbackEl.textContent = 'Opening Gmail...';

        setTimeout(() => {
            if (isMobile) {
                window.location.href = mailtoUrl;
            } else {
                window.open(gmailUrl, '_blank');
            }

            submitBtn.disabled = false;
            submitBtn.textContent = 'Send Message';
            contactForm.reset();
            feedbackEl.style.display = 'none';
        }, 1200);
    }

    // Atmosphere Carousel Slider
    function initAtmosphereSlider() {
        const track = document.getElementById('atmosphere-track');
        const prevBtn = document.getElementById('atmo-prev');
        const nextBtn = document.getElementById('atmo-next');
        const indicatorContainer = document.getElementById('atmosphere-indicators');

        if (!track) return;

        const atmoSlides = Array.from(track.children);
        if (atmoSlides.length === 0) return;

        let currentIndex = 0;
        let slideInterval;

        // Create indicator dots dynamically
        if (indicatorContainer) {
            indicatorContainer.innerHTML = '';
            atmoSlides.forEach((_, index) => {
                const dot = document.createElement('div');
                dot.className = index === 0 ? 'dot active' : 'dot';
                dot.addEventListener('click', () => {
                    goToSlide(index);
                    resetAutoSlide();
                });
                indicatorContainer.appendChild(dot);
            });
        }

        const dots = indicatorContainer ? Array.from(indicatorContainer.children) : [];

        function goToSlide(index) {
            // Bounds check
            if (index < 0) {
                currentIndex = atmoSlides.length - 1;
            } else if (index >= atmoSlides.length) {
                currentIndex = 0;
            } else {
                currentIndex = index;
            }

            atmoSlides.forEach((slide, idx) => {
                slide.classList.remove('active', 'left', 'right', 'far-left', 'far-right');

                if (idx === currentIndex) {
                    slide.classList.add('active');
                } else if (idx === (currentIndex - 1 + atmoSlides.length) % atmoSlides.length) {
                    slide.classList.add('left');
                } else if (idx === (currentIndex + 1) % atmoSlides.length) {
                    slide.classList.add('right');
                } else {
                    let diff = idx - currentIndex;
                    if (diff < -atmoSlides.length / 2) diff += atmoSlides.length;
                    if (diff > atmoSlides.length / 2) diff -= atmoSlides.length;

                    if (diff < 0) {
                        slide.classList.add('far-left');
                    } else {
                        slide.classList.add('far-right');
                    }
                }
            });

            // Update dots
            dots.forEach((dot, idx) => {
                if (idx === currentIndex) {
                    dot.classList.add('active');
                } else {
                    dot.classList.remove('active');
                }
            });
        }

        // Click on adjacent slides to focus them
        atmoSlides.forEach((slide, idx) => {
            slide.addEventListener('click', (e) => {
                if (idx !== currentIndex) {
                    e.preventDefault();
                    goToSlide(idx);
                    resetAutoSlide();
                }
            });
        });

        // Initial class mapping
        goToSlide(0);

        // Arrow triggers
        if (prevBtn) {
            prevBtn.addEventListener('click', () => {
                goToSlide(currentIndex - 1);
                resetAutoSlide();
            });
        }

        if (nextBtn) {
            nextBtn.addEventListener('click', () => {
                goToSlide(currentIndex + 1);
                resetAutoSlide();
            });
        }

        // Auto slide interval
        function startAutoSlide() {
            slideInterval = setInterval(() => {
                goToSlide(currentIndex + 1);
            }, 4500); // Shift every 4.5 seconds
        }

        function resetAutoSlide() {
            clearInterval(slideInterval);
            startAutoSlide();
        }

        // Pause on hover
        const container = track.parentElement;
        if (container) {
            container.addEventListener('mouseenter', () => {
                clearInterval(slideInterval);
            });
            container.addEventListener('mouseleave', () => {
                startAutoSlide();
            });
        }

        startAutoSlide();
    }
});
