// Function to open a modal for editing or adding a type
function openModal(action, typeId = null, typeName = '') {
    // Clear the form inputs first
    document.getElementById('new_type_name_add').value = '';  // For adding
    document.getElementById('new_type_name_rename').value = '';  // For renaming

    if (action === 'rename') {
        // Set modal to rename
        document.getElementById('type_id').value = typeId || '';  // Ensure that type_id is set for rename action
        document.getElementById('new_type_name_rename').value = typeName || '';  // Pre-fill with the current type name
        document.getElementById('renameTypeModal').style.display = 'block';  // Show rename modal
        document.getElementById('addTypeModal').style.display = 'none';  // Hide add modal if showing
    } else if (action === 'add') {
        // Set modal to add new type
        document.getElementById('addTypeModal').style.display = 'block';  // Show add modal
        document.getElementById('renameTypeModal').style.display = 'none';  // Hide rename modal if showing
    }
}

// Function to close the modal
function closeModal() {
    document.getElementById('addTypeModal').style.display = 'none';
    document.getElementById('renameTypeModal').style.display = 'none';
}
