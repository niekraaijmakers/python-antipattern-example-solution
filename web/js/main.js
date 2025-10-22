/**
 * Main JavaScript file for Student Management System
 * Uses modern JavaScript with proper organization
 */

// Utility module using IIFE pattern
const Utils = (function() {
    'use strict';
    
    /**
     * Auto-hide alerts after a delay
     */
    function initAlertAutoHide() {
        const alerts = document.querySelectorAll('.alert');
        alerts.forEach(alert => {
            setTimeout(() => {
                alert.style.transition = 'opacity 0.5s';
                alert.style.opacity = '0';
                setTimeout(() => alert.remove(), 500);
            }, 5000);
        });
    }
    
    /**
     * Add confirmation to delete forms
     */
    function initDeleteConfirmations() {
        const deleteForms = document.querySelectorAll('form[action*="delete"]');
        deleteForms.forEach(form => {
            if (!form.hasAttribute('onsubmit')) {
                form.addEventListener('submit', function(e) {
                    if (!confirm('Are you sure you want to delete this item?')) {
                        e.preventDefault();
                    }
                });
            }
        });
    }
    
    /**
     * Initialize form validation
     */
    function initFormValidation() {
        const forms = document.querySelectorAll('form');
        forms.forEach(form => {
            form.addEventListener('submit', function(e) {
                const requiredFields = form.querySelectorAll('[required]');
                let isValid = true;
                
                requiredFields.forEach(field => {
                    if (!field.value.trim()) {
                        field.style.borderColor = 'var(--danger-color)';
                        isValid = false;
                    } else {
                        field.style.borderColor = 'var(--border-color)';
                    }
                });
                
                if (!isValid) {
                    e.preventDefault();
                    alert('Please fill in all required fields');
                }
            });
        });
    }
    
    /**
     * Add smooth scrolling for internal links
     */
    function initSmoothScrolling() {
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', function (e) {
                e.preventDefault();
                const target = document.querySelector(this.getAttribute('href'));
                if (target) {
                    target.scrollIntoView({
                        behavior: 'smooth'
                    });
                }
            });
        });
    }
    
    // Public API
    return {
        init: function() {
            initAlertAutoHide();
            initDeleteConfirmations();
            initFormValidation();
            initSmoothScrolling();
        }
    };
})();

// Initialize when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', Utils.init);
} else {
    Utils.init();
}

