
    document.getElementById('submitButton').addEventListener('click', function () {
        const form = document.getElementById('enquiryForm');
        const formData = new FormData(form);

        // Add CSRF token to the request header
        const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]').value;

        fetch('/form/', {
            method: 'POST',
            headers: {
                'X-CSRFToken': csrfToken
            },
            body: formData
        })
        .then(response => response.json())
        .then(data => {
            const responseMessage = document.getElementById('responseMessage');

            if (data.status === 'success') {
                responseMessage.innerHTML = `
                    <div class="alert alert-success d-flex align-items-center" role="alert">
                        <i class="bi bi-check-circle-fill me-2"></i>
                        ${data.message}
                    </div>
                `;
            } else {
                responseMessage.innerHTML = `
                    <div class="alert alert-danger d-flex align-items-center" role="alert">
                        <i class="bi bi-x-circle-fill me-2"></i>
                        ${data.message}
                    </div>
                `;
            }
        })
        .catch(error => {
            const responseMessage = document.getElementById('responseMessage');
            responseMessage.innerHTML = `
                <div class="alert alert-danger d-flex align-items-center" role="alert">
                    <i class="bi bi-x-circle-fill me-2"></i>
                    Failed to submit form. Please try again later.
                </div>
            `;
        });
    });

