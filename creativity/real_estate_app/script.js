// Modal Logic
const modal = document.getElementById('bookingModal');
const modalPropertyTitle = document.getElementById('modalPropertyTitle');
const popup = document.getElementById('popup');

// Open Modal
function openBookingModal(propertyTitle) {
    modal.classList.add('active');
    modalPropertyTitle.textContent = `Booking for: ${propertyTitle}`;
}

// Close Modal
function closeBookingModal() {
    modal.classList.remove('active');
}

// Close modal if clicked outside of content
window.onclick = function(event) {
    if (event.target == modal) {
        closeBookingModal();
    }
}

// Handle Booking Form Submit
function handleBooking(event) {
    event.preventDefault(); // Prevent actual form submission

    // Simulate processing
    const submitBtn = document.getElementById('submitBtn');
    const originalText = submitBtn.textContent;
    
    submitBtn.textContent = "Processing...";
    submitBtn.disabled = true;

    setTimeout(() => {
        // Hide Modal
        closeBookingModal();
        
        // Show Success Popup
        showPopup();

        // Reset Button
        submitBtn.textContent = originalText;
        submitBtn.disabled = false;
        
        // Reset Form
        event.target.reset();
    }, 1000); // Fake 1 second delay
}

// Show Popup Toast
function showPopup() {
    popup.className = "popup show";
    setTimeout(function(){ 
        popup.className = popup.className.replace("show", ""); 
    }, 3000); // Hide after 3 seconds
}
