document.addEventListener('DOMContentLoaded', function () {
    let modal = document.getElementById('flashModal');
    let closeModalButtons = modal.querySelectorAll('[data-bs-dismiss="modal"]');

    function showModal() {
        modal.style.display = 'block';
    }

    function closeModal() {
        modal.style.display = 'none';
    }

    closeModalButtons.forEach(function (button) {
        button.addEventListener('click', closeModal);
    });

    showModal();
});
