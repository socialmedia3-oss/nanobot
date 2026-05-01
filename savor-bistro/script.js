/* ============================
   SAVOR BISTRO - JavaScript
   Interactive Features & Animations
   ============================ */

document.addEventListener('DOMContentLoaded', () => {

    // ============================
    // Navbar Scroll Effect
    // ============================
    const navbar = document.getElementById('navbar');
    const backToTop = document.getElementById('backToTop');

    function handleScroll() {
        const scrollY = window.scrollY;

        // Navbar background
        if (scrollY > 50) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }

        // Back to top button
        if (scrollY > 500) {
            backToTop.classList.add('visible');
        } else {
            backToTop.classList.remove('visible');
        }

        // Active nav link based on scroll position
        updateActiveNavLink();
    }

    window.addEventListener('scroll', handleScroll);
    handleScroll();

    // Back to top click
    backToTop.addEventListener('click', () => {
        window.scrollTo({ top: 0, behavior: 'smooth' });
    });

    // ============================
    // Mobile Navigation
    // ============================
    const navToggle = document.getElementById('navToggle');
    const navLinks = document.getElementById('navLinks');

    navToggle.addEventListener('click', () => {
        navToggle.classList.toggle('active');
        navLinks.classList.toggle('open');
        document.body.style.overflow = navLinks.classList.contains('open') ? 'hidden' : '';
    });

    // Close mobile nav on link click
    navLinks.querySelectorAll('.nav-link').forEach(link => {
        link.addEventListener('click', () => {
            navToggle.classList.remove('active');
            navLinks.classList.remove('open');
            document.body.style.overflow = '';
        });
    });

    // ============================
    // Active Nav Link on Scroll
    // ============================
    function updateActiveNavLink() {
        const sections = document.querySelectorAll('section[id]');
        const navLinksAll = document.querySelectorAll('.nav-link');
        let current = '';

        sections.forEach(section => {
            const sectionTop = section.offsetTop - 100;
            const sectionHeight = section.offsetHeight;

            if (window.scrollY >= sectionTop && window.scrollY < sectionTop + sectionHeight) {
                current = section.getAttribute('id');
            }
        });

        navLinksAll.forEach(link => {
            link.classList.remove('active');
            if (link.getAttribute('href') === `#${current}`) {
                link.classList.add('active');
            }
        });
    }

    // ============================
    // Menu Category Filter
    // ============================
    const menuCats = document.querySelectorAll('.menu-cat');
    const menuCards = document.querySelectorAll('.menu-card');

    menuCats.forEach(cat => {
        cat.addEventListener('click', () => {
            // Update active category button
            menuCats.forEach(c => c.classList.remove('active'));
            cat.classList.add('active');

            const category = cat.dataset.category;

            // Filter menu cards with animation
            menuCards.forEach((card, index) => {
                if (category === 'all' || card.dataset.category === category) {
                    card.style.display = '';
                    card.style.opacity = '0';
                    card.style.transform = 'translateY(20px)';

                    setTimeout(() => {
                        card.style.opacity = '1';
                        card.style.transform = 'translateY(0)';
                    }, index * 80);
                } else {
                    card.style.opacity = '0';
                    card.style.transform = 'translateY(20px)';

                    setTimeout(() => {
                        card.style.display = 'none';
                    }, 300);
                }
            });
        });
    });

    // ============================
    // Scroll Animations (Intersection Observer)
    // ============================
    const observerOptions = {
        root: null,
        rootMargin: '0px 0px -80px 0px',
        threshold: 0.1
    };

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('animated');
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);

    // Add animation classes to sections
    const animatableSections = [
        '.about-grid',
        '.menu-card',
        '.specialty-card',
        '.special-banner',
        '.testimonial-card',
        '.order-grid',
        '.section-header'
    ];

    animatableSections.forEach(selector => {
        document.querySelectorAll(selector).forEach((el, index) => {
            el.classList.add('animate-on-scroll');
            el.style.transitionDelay = `${index * 0.1}s`;
            observer.observe(el);
        });
    });

    // ============================
    // Order Form Handler
    // ============================
    const orderForm = document.getElementById('orderForm');

    orderForm.addEventListener('submit', (e) => {
        e.preventDefault();

        const formData = new FormData(orderForm);
        const name = orderForm.querySelector('input[type="text"]').value;
        const phone = orderForm.querySelector('input[type="tel"]').value;
        const menu = orderForm.querySelector('select').selectedOptions[0].text;
        const notes = orderForm.querySelector('textarea').value;

        // Create WhatsApp message
        const message = `Halo Savor Bistro! 🌿\n\n` +
            `Saya ingin memesan:\n` +
            `📋 Nama: ${name}\n` +
            `📱 No. HP: ${phone}\n` +
            `🍽️ Menu: ${menu}\n` +
            `${notes ? `📝 Catatan: ${notes}\n` : ''}` +
            `\nTerima kasih! 🙏`;

        const whatsappURL = `https://wa.me/6281234567890?text=${encodeURIComponent(message)}`;

        // Show success notification
        showNotification('Pesanan berhasil! Mengarahkan ke WhatsApp...', 'success');

        // Open WhatsApp after a short delay
        setTimeout(() => {
            window.open(whatsappURL, '_blank');
        }, 1500);

        // Reset form
        orderForm.reset();
    });

    // ============================
    // Notification System
    // ============================
    function showNotification(message, type = 'success') {
        // Remove existing notifications
        const existing = document.querySelector('.notification');
        if (existing) existing.remove();

        const notification = document.createElement('div');
        notification.className = `notification notification-${type}`;
        notification.innerHTML = `
            <span class="notification-icon">${type === 'success' ? '✅' : '⚠️'}</span>
            <span class="notification-text">${message}</span>
        `;

        // Styles
        Object.assign(notification.style, {
            position: 'fixed',
            top: '100px',
            right: '24px',
            background: type === 'success' ? '#2d6a4f' : '#e63946',
            color: 'white',
            padding: '16px 28px',
            borderRadius: '12px',
            display: 'flex',
            alignItems: 'center',
            gap: '12px',
            fontSize: '15px',
            fontWeight: '500',
            boxShadow: '0 8px 30px rgba(0,0,0,0.15)',
            zIndex: '10000',
            transform: 'translateX(120%)',
            transition: 'transform 0.4s cubic-bezier(0.4, 0, 0.2, 1)',
            fontFamily: 'Inter, sans-serif'
        });

        document.body.appendChild(notification);

        // Animate in
        requestAnimationFrame(() => {
            notification.style.transform = 'translateX(0)';
        });

        // Animate out
        setTimeout(() => {
            notification.style.transform = 'translateX(120%)';
            setTimeout(() => notification.remove(), 400);
        }, 3000);
    }

    // ============================
    // Smooth Scroll for anchor links
    // ============================
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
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

    // ============================
    // Parallax for Hero (subtle)
    // ============================
    const heroVisual = document.querySelector('.hero-visual');

    if (heroVisual && window.innerWidth > 768) {
        window.addEventListener('scroll', () => {
            const scrollY = window.scrollY;
            if (scrollY < window.innerHeight) {
                heroVisual.style.transform = `translateY(${scrollY * 0.15}px)`;
            }
        });
    }

    // ============================
    // Counter Animation for Stats
    // ============================
    function animateCounter(element, target, suffix = '') {
        let current = 0;
        const duration = 2000;
        const increment = target / (duration / 16);

        function update() {
            current += increment;
            if (current >= target) {
                current = target;
                element.textContent = target + suffix;
                return;
            }
            element.textContent = Math.floor(current) + suffix;
            requestAnimationFrame(update);
        }

        update();
    }

    // Observe hero stats for animation
    const statsSection = document.querySelector('.hero-stats');
    if (statsSection) {
        const statsObserver = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const statNumbers = entry.target.querySelectorAll('.stat-number');
                    statNumbers.forEach(stat => {
                        const text = stat.textContent;
                        if (text.includes('K+')) {
                            const num = parseFloat(text);
                            animateCounter(stat, num, 'K+');
                        } else if (text.includes('%')) {
                            const num = parseInt(text);
                            animateCounter(stat, num, '%');
                        } else if (text.includes('+')) {
                            const num = parseInt(text);
                            animateCounter(stat, num, '+');
                        }
                    });
                    statsObserver.unobserve(entry.target);
                }
            });
        }, { threshold: 0.5 });

        statsObserver.observe(statsSection);
    }

    // ============================
    // Hover tilt effect for menu cards
    // ============================
    if (window.innerWidth > 768) {
        menuCards.forEach(card => {
            card.addEventListener('mousemove', (e) => {
                const rect = card.getBoundingClientRect();
                const x = e.clientX - rect.left;
                const y = e.clientY - rect.top;
                const centerX = rect.width / 2;
                const centerY = rect.height / 2;

                const rotateX = (y - centerY) / centerY * -3;
                const rotateY = (x - centerX) / centerX * 3;

                card.style.transform = `translateY(-8px) perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg)`;
            });

            card.addEventListener('mouseleave', () => {
                card.style.transform = 'translateY(0) perspective(1000px) rotateX(0) rotateY(0)';
            });
        });
    }

    // ============================
    // Typed effect for hero (optional visual polish)
    // ============================
    const heroHighlight = document.querySelector('.hero-highlight');
    const words = ['Sehat & Lezat', 'Segar & Organik', 'Alami & Bergizi'];
    let wordIndex = 0;

    function cycleWords() {
        if (!heroHighlight) return;

        heroHighlight.style.opacity = '0';
        heroHighlight.style.transform = 'translateY(10px)';

        setTimeout(() => {
            wordIndex = (wordIndex + 1) % words.length;
            heroHighlight.textContent = words[wordIndex];
            heroHighlight.style.opacity = '1';
            heroHighlight.style.transform = 'translateY(0)';
        }, 400);
    }

    // Apply transition to hero highlight
    if (heroHighlight) {
        heroHighlight.style.transition = 'opacity 0.4s ease, transform 0.4s ease';
        heroHighlight.style.display = 'inline-block';
        setInterval(cycleWords, 3500);
    }

    // Log welcome message
    console.log(
        '%c🌿 Savor Bistro %c Fresh, Healthy & Organic ',
        'background: #2d6a4f; color: white; padding: 8px 12px; border-radius: 4px 0 0 4px; font-weight: bold;',
        'background: #b7e4c7; color: #1b4332; padding: 8px 12px; border-radius: 0 4px 4px 0;'
    );
});
