// Main JavaScript for Road Issue Tracker

// Auto-hide flash messages after 5 seconds
document.addEventListener('DOMContentLoaded', function() {
    const alerts = document.querySelectorAll('.alert');
    
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            alert.style.transition = 'opacity 0.5s';
            setTimeout(() => {
                alert.style.display = 'none';
            }, 500);
        }, 5000);
    });
});

// Confirm delete actions
function confirmDelete(message = 'Are you sure you want to delete this?') {
    return confirm(message);
}

// Form validation helper
function validateForm(formId) {
    const form = document.getElementById(formId);
    if (!form) return true;
    
    const requiredFields = form.querySelectorAll('[required]');
    let isValid = true;
    
    requiredFields.forEach(field => {
        if (!field.value.trim()) {
            field.style.borderColor = 'red';
            isValid = false;
        } else {
            field.style.borderColor = '';
        }
    });
    
    return isValid;
}

// Password match validation for registration
const registerForm = document.querySelector('form[action*="register"]');
if (registerForm) {
    registerForm.addEventListener('submit', function(e) {
        const password = document.getElementById('password').value;
        const confirmPassword = document.getElementById('confirm_password').value;
        
        if (password !== confirmPassword) {
            e.preventDefault();
            alert('Passwords do not match!');
            return false;
        }
    });
}

// Responsive table handling
function makeTablesResponsive() {
    const tables = document.querySelectorAll('.complaints-table');
    
    tables.forEach(table => {
        if (window.innerWidth < 768) {
            table.style.fontSize = '0.875rem';
        } else {
            table.style.fontSize = '1rem';
        }
    });
}

window.addEventListener('resize', makeTablesResponsive);
document.addEventListener('DOMContentLoaded', makeTablesResponsive);

// Status badge color update
function updateStatusColors() {
    const statusBadges = document.querySelectorAll('.status-badge');
    
    statusBadges.forEach(badge => {
        const status = badge.textContent.trim().toLowerCase();
        
        if (status === 'pending') {
            badge.style.background = '#fff3cd';
            badge.style.color = '#856404';
        } else if (status === 'in progress') {
            badge.style.background = '#d1ecf1';
            badge.style.color = '#0c5460';
        } else if (status === 'resolved') {
            badge.style.background = '#d4edda';
            badge.style.color = '#155724';
        }
    });
}

document.addEventListener('DOMContentLoaded', updateStatusColors);

// Smooth scroll to top
function scrollToTop() {
    window.scrollTo({
        top: 0,
        behavior: 'smooth'
    });
}

// Add scroll to top button if page is long
window.addEventListener('scroll', function() {
    if (window.scrollY > 500) {
        let scrollBtn = document.getElementById('scrollToTop');
        if (!scrollBtn) {
            scrollBtn = document.createElement('button');
            scrollBtn.id = 'scrollToTop';
            scrollBtn.innerHTML = '↑';
            scrollBtn.style.cssText = `
                position: fixed;
                bottom: 20px;
                right: 20px;
                width: 50px;
                height: 50px;
                border-radius: 50%;
                background: #007bff;
                color: white;
                border: none;
                font-size: 24px;
                cursor: pointer;
                box-shadow: 0 2px 10px rgba(0,0,0,0.2);
                z-index: 1000;
            `;
            scrollBtn.onclick = scrollToTop;
            document.body.appendChild(scrollBtn);
        }
    } else {
        const scrollBtn = document.getElementById('scrollToTop');
        if (scrollBtn) {
            scrollBtn.remove();
        }
    }
});
