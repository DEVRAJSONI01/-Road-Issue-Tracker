// Complaint form specific JavaScript

// Get user's current location
function getLocation() {
    if (navigator.geolocation) {
        navigator.geolocation.getCurrentPosition(
            function(position) {
                document.getElementById('latitude').value = position.coords.latitude.toFixed(6);
                document.getElementById('longitude').value = position.coords.longitude.toFixed(6);
                
                // Show success message
                showLocationSuccess();
            },
            function(error) {
                let errorMsg = 'Unable to get location. ';
                switch(error.code) {
                    case error.PERMISSION_DENIED:
                        errorMsg += 'Please allow location access.';
                        break;
                    case error.POSITION_UNAVAILABLE:
                        errorMsg += 'Location information unavailable.';
                        break;
                    case error.TIMEOUT:
                        errorMsg += 'Location request timed out.';
                        break;
                }
                alert(errorMsg);
            },
            {
                enableHighAccuracy: true,
                timeout: 10000,
                maximumAge: 0
            }
        );
    } else {
        alert('Geolocation is not supported by your browser.');
    }
}

function showLocationSuccess() {
    const latInput = document.getElementById('latitude');
    const originalBorder = latInput.style.borderColor;
    
    latInput.style.borderColor = '#28a745';
    document.getElementById('longitude').style.borderColor = '#28a745';
    
    setTimeout(() => {
        latInput.style.borderColor = originalBorder;
        document.getElementById('longitude').style.borderColor = originalBorder;
    }, 2000);
}

// Image preview
const imageInput = document.getElementById('image');
if (imageInput) {
    imageInput.addEventListener('change', function(e) {
        const file = e.target.files[0];
        const preview = document.getElementById('imagePreview');
        
        if (file) {
            // Check file size (5MB max)
            const maxSize = 5 * 1024 * 1024; // 5MB in bytes
            if (file.size > maxSize) {
                alert('File size must be less than 5MB');
                imageInput.value = '';
                preview.innerHTML = '';
                return;
            }
            
            // Check file type
            const allowedTypes = ['image/png', 'image/jpeg', 'image/jpg', 'image/gif'];
            if (!allowedTypes.includes(file.type)) {
                alert('Only PNG, JPG, JPEG, and GIF files are allowed');
                imageInput.value = '';
                preview.innerHTML = '';
                return;
            }
            
            // Show preview
            const reader = new FileReader();
            reader.onload = function(e) {
                preview.innerHTML = `
                    <img src="${e.target.result}" alt="Preview" style="max-width: 200px; border-radius: 8px; margin-top: 10px;">
                    <p style="margin-top: 5px; color: #28a745;">✓ Image ready to upload</p>
                `;
            };
            reader.readAsDataURL(file);
        } else {
            preview.innerHTML = '';
        }
    });
}

// Form validation before submit
const complaintForm = document.getElementById('complaintForm');
if (complaintForm) {
    complaintForm.addEventListener('submit', function(e) {
        const category = document.getElementById('category').value;
        const location = document.getElementById('location').value;
        const description = document.getElementById('description').value;
        
        if (!category || !location || !description) {
            e.preventDefault();
            alert('Please fill in all required fields (Category, Location, and Description)');
            return false;
        }
        
        // Check description length
        if (description.length < 10) {
            e.preventDefault();
            alert('Please provide a more detailed description (at least 10 characters)');
            return false;
        }
        
        // Show loading state
        const submitBtn = complaintForm.querySelector('button[type="submit"]');
        submitBtn.disabled = true;
        submitBtn.textContent = 'Submitting...';
        
        return true;
    });
}

// Character counter for description
const descriptionField = document.getElementById('description');
if (descriptionField) {
    const counterDiv = document.createElement('div');
    counterDiv.style.cssText = 'text-align: right; font-size: 0.875rem; color: #6c757d; margin-top: 0.25rem;';
    descriptionField.parentElement.appendChild(counterDiv);
    
    function updateCounter() {
        const length = descriptionField.value.length;
        const minLength = 10;
        
        if (length < minLength) {
            counterDiv.textContent = `${length} / ${minLength} characters (minimum)`;
            counterDiv.style.color = '#dc3545';
        } else {
            counterDiv.textContent = `${length} characters`;
            counterDiv.style.color = '#28a745';
        }
    }
    
    descriptionField.addEventListener('input', updateCounter);
    updateCounter();
}

// Auto-fill location based on browser
function suggestLocation() {
    if (navigator.geolocation) {
        navigator.geolocation.getCurrentPosition(
            function(position) {
                // Use reverse geocoding API if available
                // For now, just fill coordinates
                const lat = position.coords.latitude.toFixed(6);
                const lon = position.coords.longitude.toFixed(6);
                
                document.getElementById('latitude').value = lat;
                document.getElementById('longitude').value = lon;
                
                // You can integrate with a geocoding API here to get address
                console.log(`Location detected: ${lat}, ${lon}`);
            },
            function(error) {
                console.log('Location detection failed:', error);
            }
        );
    }
}

// Category selection helper
const categorySelect = document.getElementById('category');
if (categorySelect) {
    categorySelect.addEventListener('change', function() {
        const category = this.value;
        const descriptionField = document.getElementById('description');
        
        // Provide helpful prompts based on category
        const prompts = {
            'Pothole': 'Describe the size, depth, and exact location of the pothole...',
            'Garbage Dump': 'Describe the amount and type of garbage accumulated...',
            'Broken Streetlight': 'Mention the streetlight number or nearest landmark...',
            'Damaged Road': 'Describe the extent and type of road damage...',
            'Water Logging': 'Mention the depth and area affected by water logging...',
            'Damaged Footpath': 'Describe the damage and risk level...',
            'Other': 'Describe the infrastructure issue in detail...'
        };
        
        if (category && prompts[category] && !descriptionField.value) {
            descriptionField.placeholder = prompts[category];
        }
    });
}
