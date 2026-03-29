// ===== SMOOTH SCROLL =====
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// ===== BUTTON RIPPLE EFFECT =====
document.querySelectorAll('.btn').forEach(button => {
    button.addEventListener('click', function(e) {
        const ripple = document.createElement('span');
        const rect = this.getBoundingClientRect();
        const size = Math.max(rect.width, rect.height);
        const x = e.clientX - rect.left - size / 2;
        const y = e.clientY - rect.top - size / 2;

        ripple.style.width = ripple.style.height = size + 'px';
        ripple.style.left = x + 'px';
        ripple.style.top = y + 'px';
        ripple.classList.add('ripple');

        this.appendChild(ripple);

        setTimeout(() => ripple.remove(), 600);
    });
});

// Add ripple styles if not present
if (!document.querySelector('style[data-ripple]')) {
    const rippleStyle = document.createElement('style');
    rippleStyle.setAttribute('data-ripple', 'true');
    rippleStyle.textContent = `
        .btn {
            position: relative;
            overflow: hidden;
        }
        .ripple {
            position: absolute;
            border-radius: 50%;
            background: rgba(255, 255, 255, 0.6);
            transform: scale(0);
            animation: rippleAnimation 600ms ease-out;
            pointer-events: none;
        }
        @keyframes rippleAnimation {
            to {
                transform: scale(4);
                opacity: 0;
            }
        }
    `;
    document.head.appendChild(rippleStyle);
}

// ===== FORM VALIDATION ANIMATIONS =====
const forms = document.querySelectorAll('form');
forms.forEach(form => {
    form.addEventListener('submit', function(e) {
        const inputs = this.querySelectorAll('input, select, textarea');
        let isValid = true;

        inputs.forEach(input => {
            if (!input.value.trim() && input.hasAttribute('required')) {
                isValid = false;
                input.classList.add('is-invalid');
                input.classList.remove('is-valid');
                addShakeAnimation(input);
            } else if (input.value.trim()) {
                input.classList.remove('is-invalid');
                input.classList.add('is-valid');
            }
        });

        if (!isValid) {
            e.preventDefault();
        }
    });

    form.querySelectorAll('input, select, textarea').forEach(input => {
        input.addEventListener('input', function() {
            if (this.value.trim()) {
                this.classList.remove('is-invalid');
                this.classList.add('is-valid');
            } else {
                this.classList.remove('is-valid');
            }
        });
    });
});

// Shake animation
function addShakeAnimation(element) {
    element.style.animation = 'shake 0.5s ease-in-out';
    setTimeout(() => {
        element.style.animation = '';
    }, 500);
}

if (!document.querySelector('style[data-shake]')) {
    const shakeStyle = document.createElement('style');
    shakeStyle.setAttribute('data-shake', 'true');
    shakeStyle.textContent = `
        @keyframes shake {
            0%, 100% { transform: translateX(0); }
            25% { transform: translateX(-10px); }
            75% { transform: translateX(10px); }
        }
        .is-invalid {
            border-color: #dc3545 !important;
            background-color: rgba(220, 53, 69, 0.05) !important;
        }
        .is-valid {
            border-color: #198754 !important;
            background-color: rgba(25, 135, 84, 0.05) !important;
        }
    `;
    document.head.appendChild(shakeStyle);
}

// ===== SCROLL ANIMATIONS =====
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
            observer.unobserve(entry.target);
        }
    });
}, observerOptions);

document.querySelectorAll('.card, h2, h3, .feature-card, .stat-box').forEach(element => {
    element.style.opacity = '0';
    element.style.transform = 'translateY(30px)';
    element.style.transition = 'all 0.6s ease';
    observer.observe(element);
});

// ===== CARD HOVER EFFECT =====
document.querySelectorAll('.card').forEach(card => {
    card.addEventListener('mouseenter', function() {
        this.style.transform = 'translateY(-8px) scale(1.02)';
    });

    card.addEventListener('mouseleave', function() {
        this.style.transform = 'translateY(0) scale(1)';
    });
});

// ===== ACTIVE LINK HIGHLIGHT =====
window.addEventListener('scroll', () => {
    document.querySelectorAll('.nav-link').forEach(link => {
        const section = document.querySelector(link.getAttribute('href'));
        if (section) {
            const rect = section.getBoundingClientRect();
            if (rect.top <= 100 && rect.bottom >= 100) {
                document.querySelectorAll('.nav-link').forEach(l => l.classList.remove('active'));
                link.classList.add('active');
            }
        }
    });
});

// ===== HEADER SCROLL EFFECT =====
let lastScrollTop = 0;
const navbar = document.querySelector('.navbar');

if (navbar) {
    window.addEventListener('scroll', () => {
        let currentScroll = window.pageYOffset || document.documentElement.scrollTop;

        if (currentScroll > 50) {
            navbar.style.boxShadow = '0 10px 40px rgba(13, 110, 253, 0.3)';
            navbar.style.padding = '0.5rem 0';
        } else {
            navbar.style.boxShadow = '0 4px 30px rgba(13, 110, 253, 0.2)';
            navbar.style.padding = '1rem 0';
        }

        lastScrollTop = currentScroll <= 0 ? 0 : currentScroll;
    });
}

// ===== TOOLTIP INITIALIZATION =====
document.addEventListener('DOMContentLoaded', () => {
    if (typeof bootstrap !== 'undefined') {
        document.querySelectorAll('[data-bs-toggle="tooltip"]').forEach(el => {
            new bootstrap.Tooltip(el);
        });
    }
});

// ===== DARK MODE TOGGLE =====
const darkModeToggle = document.getElementById('darkModeToggle');
if (darkModeToggle) {
    darkModeToggle.addEventListener('click', () => {
        document.body.classList.toggle('dark-mode');
        localStorage.setItem('darkMode', document.body.classList.contains('dark-mode'));
    });

    // Load dark mode preference
    if (localStorage.getItem('darkMode') === 'true') {
        document.body.classList.add('dark-mode');
    }
}

// ===== COUNTER ANIMATION =====
function animateCounter(element, target, duration = 2000) {
    let current = 0;
    const increment = target / (duration / 16);
    const timer = setInterval(() => {
        current += increment;
        if (current >= target) {
            element.textContent = target;
            clearInterval(timer);
        } else {
            element.textContent = Math.floor(current);
        }
    }, 16);
}

// Animate counters when they come into view
const counterObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            const statNumber = entry.target.querySelector('.stat-number');
            if (statNumber && !statNumber.dataset.animated) {
                const value = parseInt(statNumber.textContent);
                animateCounter(statNumber, value);
                statNumber.dataset.animated = 'true';
                counterObserver.unobserve(entry.target);
            }
        }
    });
}, { threshold: 0.5 });

document.querySelectorAll('.stat-box').forEach(box => {
    counterObserver.observe(box);
});

// ===== PROGRESS BAR ANIMATION =====
function animateProgressBar(element, targetWidth, duration = 1500) {
    let currentWidth = 0;
    const increment = targetWidth / (duration / 16);
    const timer = setInterval(() => {
        currentWidth += increment;
        if (currentWidth >= targetWidth) {
            element.style.width = targetWidth + '%';
            clearInterval(timer);
        } else {
            element.style.width = currentWidth + '%';
        }
    }, 16);
}

const progressObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            const progressBar = entry.target;
            const targetWidth = progressBar.getAttribute('aria-valuenow');
            if (targetWidth && !progressBar.dataset.animated) {
                animateProgressBar(progressBar, parseInt(targetWidth));
                progressBar.dataset.animated = 'true';
                progressObserver.unobserve(entry.target);
            }
        }
    });
}, { threshold: 0.5 });

document.querySelectorAll('.progress-bar').forEach(bar => {
    progressObserver.observe(bar);
});

// ===== FORM FOCUS ANIMATION =====
document.querySelectorAll('.form-control, .form-select').forEach(input => {
    input.addEventListener('focus', function() {
        this.parentElement.classList.add('focused');
        this.style.transform = 'scale(1.02)';
    });

    input.addEventListener('blur', function() {
        this.parentElement.classList.remove('focused');
        this.style.transform = 'scale(1)';
    });
});

// ===== LOADING STATE =====
function setLoadingState(element, isLoading) {
    if (isLoading) {
        element.setAttribute('disabled', 'disabled');
        element.dataset.originalText = element.textContent;
        element.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Loading...';
        element.classList.add('loading');
    } else {
        element.removeAttribute('disabled');
        element.textContent = element.dataset.originalText;
        element.classList.remove('loading');
    }
}

// ===== ALERT AUTO-DISMISS =====
document.querySelectorAll('.alert').forEach(alert => {
    if (alert.classList.contains('alert-dismissible')) {
        setTimeout(() => {
            const closeBtn = alert.querySelector('.btn-close');
            if (closeBtn) {
                closeBtn.click();
            }
        }, 5000);
    }
});

// ===== PARALLAX EFFECT =====
window.addEventListener('scroll', () => {
    document.querySelectorAll('[data-parallax]').forEach(element => {
        const scrollPos = window.pageYOffset;
        const elementPos = element.offsetTop;
        const speed = element.getAttribute('data-parallax') || 0.5;
        
        if (scrollPos + window.innerHeight > elementPos) {
            element.style.transform = `translateY(${scrollPos * speed}px)`;
        }
    });
});

// ===== SMOOTH PAGE TRANSITIONS =====
document.addEventListener('DOMContentLoaded', () => {
    document.body.style.opacity = '0';
    setTimeout(() => {
        document.body.style.transition = 'opacity 0.5s ease';
        document.body.style.opacity = '1';
    }, 100);
});

// ===== KEYBOARD SHORTCUTS =====
document.addEventListener('keydown', (e) => {
    // Ctrl/Cmd + K for search
    if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
        e.preventDefault();
        const searchInput = document.querySelector('[data-search]');
        if (searchInput) searchInput.focus();
    }

    // Esc to close modals
    if (e.key === 'Escape') {
        document.querySelectorAll('.modal.show').forEach(modal => {
            const bsModal = bootstrap.Modal.getInstance(modal);
            if (bsModal) bsModal.hide();
        });
    }
});

// ===== ENHANCE CHECKBOXES =====
document.querySelectorAll('.form-check-input').forEach(checkbox => {
    checkbox.addEventListener('change', function() {
        const card = this.closest('.symptom-card') || this.closest('.form-check');
        if (card) {
            if (this.checked) {
                card.style.borderColor = 'var(--primary-color)';
                card.style.background = 'rgba(13, 110, 253, 0.02)';
            } else {
                card.style.borderColor = '';
                card.style.background = '';
            }
        }
    });
});

// ===== SMOOTH SUBMIT =====
document.querySelectorAll('form').forEach(form => {
    form.addEventListener('submit', function(e) {
        const submitBtn = this.querySelector('[type="submit"]');
        if (submitBtn && !this.classList.contains('no-loading')) {
            setLoadingState(submitBtn, true);
        }
    });
});

// ===== NOTIFICATION SYSTEM =====
function showNotification(message, type = 'info', duration = 3000) {
    const notification = document.createElement('div');
    notification.className = `alert alert-${type} position-fixed`;
    notification.style.cssText = `
        top: 100px;
        right: 20px;
        z-index: 9999;
        max-width: 400px;
        animation: slideInRight 0.3s ease;
    `;
    notification.textContent = message;
    
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.style.animation = 'slideInLeft 0.3s ease reverse';
        setTimeout(() => notification.remove(), 300);
    }, duration);
}

// ===== COPY TO CLIPBOARD =====
document.querySelectorAll('[data-copy]').forEach(element => {
    element.addEventListener('click', function() {
        const textToCopy = this.getAttribute('data-copy');
        navigator.clipboard.writeText(textToCopy).then(() => {
            showNotification('Copied to clipboard!', 'success');
        }).catch(() => {
            showNotification('Failed to copy', 'danger');
        });
    });
});

// ===== LAZY LOAD IMAGES =====
if ('IntersectionObserver' in window) {
    const imageObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                img.src = img.dataset.src || img.src;
                img.classList.remove('lazy');
                imageObserver.unobserve(img);
            }
        });
    });

    document.querySelectorAll('img[data-src]').forEach(img => {
        imageObserver.observe(img);
    });
}

// ===== PAGE VISIBILITY HANDLER =====
document.addEventListener('visibilitychange', () => {
    if (document.hidden) {
        console.log('Page is hidden');
    } else {
        console.log('Page is visible');
    }
});

// ===== PREVENT DOUBLE SUBMIT =====
document.querySelectorAll('form').forEach(form => {
    form.addEventListener('submit', function() {
        const submits = this.querySelectorAll('[type="submit"]');
        submits.forEach(btn => {
            btn.disabled = true;
            btn.style.opacity = '0.6';
        });
    });
});

// ===== MOBILE MENU ANIMATION =====
const menuToggle = document.querySelector('[data-bs-toggle="collapse"]');
if (menuToggle) {
    menuToggle.addEventListener('click', function() {
        this.classList.toggle('active');
    });
}

// ===== RESIZE HANDLER =====
let resizeTimer;
window.addEventListener('resize', () => {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(() => {
        // Adjust animations for smaller screens
        if (window.innerWidth < 768) {
            document.body.classList.add('mobile-view');
        } else {
            document.body.classList.remove('mobile-view');
        }
    }, 250);
});

// Trigger resize check on load
window.dispatchEvent(new Event('resize'));

console.log('✅ All animations and effects loaded successfully!');