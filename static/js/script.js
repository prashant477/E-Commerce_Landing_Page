// Modern UI Javascript for Aura E-commerce (2026 aesthetics)

document.addEventListener('DOMContentLoaded', function() {
    console.log('Aura Core initialized.');

    // Initialize Bootstrap Tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'))
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl)
    });

    const globalLoader = document.getElementById('globalLoader');

    // Add loading overlay to forms upon submission
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            // Check if it's the search block form; maybe don't load for that
            if (!this.classList.contains('no-loader')) {
                // Use setTimeout to allow inline onsubmit (like confirm) to prevent default first
                setTimeout(() => {
                    if (!e.defaultPrevented) {
                        const submitBtn = this.querySelector('button[type="submit"]');
                        if (submitBtn) {
                            submitBtn.classList.add('disabled');
                            submitBtn.style.opacity = '0.7';
                        }
                        if (globalLoader) {
                            globalLoader.classList.add('active');
                        }
                    }
                }, 10);
            }
        });
    });

    // Handle Quick View Modal Population & CSRF dynamically
    const quickViewButtons = document.querySelectorAll('.quick-view-btn');
    const quickViewModalEl = document.getElementById('quickViewModal');
    
    if (quickViewModalEl) {
        const quickView = new bootstrap.Modal(quickViewModalEl);
        
        quickViewButtons.forEach(btn => {
            btn.addEventListener('click', function(e) {
                e.preventDefault();
                const data = this.dataset;
                
                document.getElementById('qv-name').textContent = data.name;
                document.getElementById('qv-price').textContent = '₹' + data.price;
                document.getElementById('qv-desc').textContent = data.description;
                document.getElementById('qv-img').src = data.image;
                document.getElementById('qv-details-btn').href = '/product/' + data.id;
                
                // Set the correct action endpoint for the cart form
                const cartForm = document.getElementById('qv-cart-form');
                if(cartForm) {
                    cartForm.action = '/add_to_cart/' + data.id;
                }
                
                quickView.show();
            });
        });
    }

    // Live Search specific to new top navbar
    const globalSearch = document.getElementById('globalSearch');
    const searchSuggestionsBox = document.getElementById('searchSuggestionsBox');

    if (globalSearch && searchSuggestionsBox) {
        let debounceTimer;
        
        globalSearch.addEventListener('input', function() {
            const query = this.value.trim();
            clearTimeout(debounceTimer);
            
            if (query.length < 2) {
                searchSuggestionsBox.classList.add('d-none');
                searchSuggestionsBox.innerHTML = '';
                return;
            }
            
            debounceTimer = setTimeout(() => {
                fetch('/suggestions?q=' + encodeURIComponent(query))
                    .then(r => r.json())
                    .then(data => {
                        searchSuggestionsBox.innerHTML = '';
                        if (data.length > 0) {
                            data.forEach(item => {
                                // Create elegant list items
                                const a = document.createElement('a');
                                a.href = '/product/' + item.id;
                                a.className = 'search-suggestion-item';
                                
                                // Resolving image properly from the response (since we don't have image_url in JSON serialization, relying on basic fallback in JS)
                                let imgUrl = "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=80&q=80";
                                if (item.image) {
                                    if (item.image.startsWith('http')) imgUrl = item.image;
                                    else imgUrl = '/static/uploads/' + item.image;
                                }
                                
                                a.innerHTML = `
                                    <img src="${imgUrl}" class="search-suggestion-img" alt="${item.name}">
                                    <div class="flex-grow-1 text-truncate">
                                        <div class="fw-bold fs-6 text-dark">${item.name}</div>
                                        <div class="text-primary fw-bold text-sm">₹${item.price.toFixed(2)}</div>
                                    </div>
                                `;
                                searchSuggestionsBox.appendChild(a);
                            });
                            searchSuggestionsBox.classList.remove('d-none');
                        } else {
                            searchSuggestionsBox.innerHTML = '<div class="p-3 text-muted text-center small">No products found</div>';
                            searchSuggestionsBox.classList.remove('d-none');
                        }
                    });
            }, 300);
        });
        
        // Hide box when clicking outside
        document.addEventListener('click', (e) => {
            if (!globalSearch.contains(e.target) && !searchSuggestionsBox.contains(e.target)) {
                searchSuggestionsBox.classList.add('d-none');
            }
        });
    }

    // Fade out alerts after 5 seconds visually smooth
    const alerts = document.querySelectorAll('.alert:not(.alert-danger)');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.classList.remove('show');
            setTimeout(() => alert.remove(), 400); // Wait for transition
        }, 5000);
    });
});