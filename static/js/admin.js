document.addEventListener('DOMContentLoaded', function () {
    const tableHead = document.getElementById('table-head');
    const tableBody = document.getElementById('table-body');
    const errorMessageDiv = document.getElementById('error-message');  // Area displaying error messages

    // Load user data based on the selected role
    async function loadUserData(role) {
        try {
            // Clear the previous error message
            errorMessageDiv.textContent = '';

            const response = await fetch(`/administrator_main/users/${role}s`); // Request different APIs based on roles

            // 检查响应状态
            if (!response.ok) {
                const errorData = await response.json();
                throw new Error(errorData.error || 'Failed to fetch user data');
            }

            const users = await response.json();

            // If the returned user data does not have a department field (for teacher), an error message will be displayed
            if (role === 'teacher') {
                users.forEach(user => {
                    if (!user.department) {
                        throw new Error('Missing department data for some teachers');
                    }
                });
            }

            updateTableHeader(role);
            updateTableBody(users, role);

        } catch (error) {
            console.error("Error loading user data:", error);
            updateTableBody([], role);  // Display 'No users of this type' when there is no data available
            showError(error.message);
        }
    }


    // Display error message
    function showError(message) {
        errorMessageDiv.textContent = `Error: ${message}`;
        errorMessageDiv.style.display = 'block';  // Display error message area
    }

    // Update header
    function updateTableHeader(role) {
        tableHead.innerHTML = '';
        let headers;

        if (role === 'student' || role === 'teacher') {
            headers = ['Name', 'Email', 'Department', 'Account Status', 'Action'];
        } else {
            headers = ['Name', 'Email', 'Account Status', 'Action'];
        }

        const headerRow = document.createElement('tr');
        headers.forEach(text => {
            const th = document.createElement('th');
            th.textContent = text;
            headerRow.appendChild(th);
        });
        tableHead.appendChild(headerRow);
    }

    // Update table content
    function updateTableBody(users, role) {
        tableBody.innerHTML = '';

        if (users.length === 0) {
            const row = document.createElement('tr');
            const cell = document.createElement('td');
            cell.colSpan = role === 'student' || role === 'teacher' ? 5 : 4;
            cell.textContent = "No accounts exist for this type";
            row.appendChild(cell);
            tableBody.appendChild(row);
        } else {
            users.forEach(user => {
                const row = document.createElement('tr');

                const nameCell = document.createElement('td');
                nameCell.textContent = user.name;
                row.appendChild(nameCell);

                const emailCell = document.createElement('td');
                emailCell.textContent = user.email;
                row.appendChild(emailCell);

                if (role === 'student' || role === 'teacher') {
                    const departmentCell = document.createElement('td');
                    departmentCell.textContent = user.department || 'N/A';
                    row.appendChild(departmentCell);
                }

                const statusCell = document.createElement('td');
                statusCell.textContent = "Available"; // Dynamically set according to demand
                row.appendChild(statusCell);

                const actionCell = document.createElement('td');
                const deleteLink = document.createElement('a');
                deleteLink.href = "#";
                deleteLink.textContent = "Delete";
                deleteLink.addEventListener('click', function (e) {
                    e.preventDefault();  // Prevent page redirection
                    deleteUser(user.id, row);  // Call the function to delete users
                });
                actionCell.appendChild(deleteLink);
                row.appendChild(actionCell);

                tableBody.appendChild(row);
            });
        }
    }

// Delete confirmation modal
    function confirmDelete(user, row) {
        // Check if the user is an administrator
        if (sessionStorage.getItem('user_role') === 'administrator') {
            // Show the modal for confirmation when deleting
            const modal = document.getElementById('confirmDeleteModal');
            const confirmButton = document.getElementById('confirmDeleteBtn');
            const cancelButton = document.getElementById('cancelDeleteBtn');
            const confirmationMessage = document.getElementById('confirmationMessage');

            // Display the user's name in the confirmation message
            confirmationMessage.textContent = `Are you sure you want to delete the user "${user.name}"?`;

            // Show the modal
            modal.style.display = 'flex';

            // On clicking the confirm button
            confirmButton.addEventListener('click', function () {
                // Call the function to delete the user only after confirmation
                deleteUser(user.id, row);
                modal.style.display = 'none';  // Close the modal after deletion
            });

            // On clicking the cancel button
            cancelButton.addEventListener('click', function () {
                modal.style.display = 'none';  // Close the modal without deleting
            });
        } else {
            alert("You cannot delete your own account!");  // Alert if trying to delete own account
        }
    }

// Delete user
    async function deleteUser(userId, row) {
        try {
            const response = await fetch(`/administrator_main/users/${userId}`, {
                method: 'DELETE',  // Send DELETE request
            });

            if (!response.ok) {
                throw new Error('Failed to delete user');  // Handle response errors
            }

            const result = await response.json();  // Parse the response as JSON
            alert(`${result.message} has been removed from the system.`);  // Alert user deletion success

            // Remove the row from the table
            row.remove();
        } catch (error) {
            console.error("Error deleting user:", error);
            showError(error.message);  // Show error message
        }
    }

    // Monitor user type selection
    document.querySelectorAll('.user-types li').forEach(item => {
        item.addEventListener('click', () => {
            document.querySelector('.user-types .selected').classList.remove('selected');
            item.classList.add('selected');
            const role = item.getAttribute('data-role');
            loadUserData(role);
        });
    });

    // Default loading of student data
    loadUserData('student');
});
