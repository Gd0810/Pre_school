document.addEventListener('DOMContentLoaded', function () {
    const termsCheckbox = document.getElementById('termsCheckbox');
    const submitButton = document.getElementById('submitButton');
    const acceptTerms = document.getElementById('acceptTerms');
    const cancelTerms = document.getElementById('cancelTerms');
    const termsContainer = document.getElementById('termsContainer');
    const imageContainer = document.getElementById('imageContainer');
    const termsLink = document.getElementById('termsLink');

    // Enable/Disable Submit Button based on checkbox state
    termsCheckbox.addEventListener('change', function () {
        submitButton.disabled = !termsCheckbox.checked;
    });

    // Toggle Terms and Conditions container and Image on Terms Link Click
    termsLink.addEventListener('click', function () {
        imageContainer.style.display = 'none';  // Hide image
        termsContainer.style.display = 'block'; // Show terms container
    });

    // Handle "OK" button for Terms and Conditions
    acceptTerms.addEventListener('click', function () {
        // Automatically check the checkbox and enable the submit button
        termsCheckbox.checked = true;
        submitButton.disabled = false;

        // Hide the terms container and show the image again
        imageContainer.style.display = 'block';
        termsContainer.style.display = 'none';
    });

    // Handle "Cancel" button for Terms and Conditions
    cancelTerms.addEventListener('click', function () {
        // Hide the terms container and show the image again
        imageContainer.style.display = 'block';
        termsContainer.style.display = 'none';
    });

    // Ensure form is not submitted if checkbox is unchecked
    const form = document.getElementById('appointmentForm');
    form.addEventListener('submit', function (event) {
        if (!termsCheckbox.checked) {
            event.preventDefault();
            alert('Please accept the terms and conditions before submitting.');
        }
    });
});