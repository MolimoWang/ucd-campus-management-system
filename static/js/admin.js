document.addEventListener('DOMContentLoaded', function () {
    const tableHead = document.getElementById('table-head');
    const tableBody = document.getElementById('table-body');
    const errorMessageDiv = document.getElementById('error-message');  // 显示错误信息的区域

    // 根据所选角色加载用户数据
   async function loadUserData(role) {
    try {
        // 清除上次的错误信息
        errorMessageDiv.textContent = '';

        const response = await fetch(`/administrator_main/users/${role}s`); // 根据角色请求不同的API

        // 检查响应状态
        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.error || 'Failed to fetch user data');
        }

        const users = await response.json();

        // 如果返回的用户数据没有department字段（对于teacher），则提示错误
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
         updateTableBody([], role);  // 没有数据时显示 "没有这个类型的用户"
        showError(error.message);
    }
}


    // 显示错误信息
    function showError(message) {
        errorMessageDiv.textContent = `Error: ${message}`;
        errorMessageDiv.style.display = 'block';  // 显示错误信息区域
    }

    // 更新表头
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

    // 更新表格内容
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
                statusCell.textContent = "Available"; // 根据需求动态设置
                row.appendChild(statusCell);

                const actionCell = document.createElement('td');
                const deleteLink = document.createElement('a');
                deleteLink.href = "#";
                deleteLink.textContent = "Delete";
                deleteLink.addEventListener('click', function (e) {
                    e.preventDefault();  // 防止页面跳转
                    deleteUser(user.id, row);  // 调用删除用户的函数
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



    // 监听用户类型选择
    document.querySelectorAll('.user-types li').forEach(item => {
        item.addEventListener('click', () => {
            document.querySelector('.user-types .selected').classList.remove('selected');
            item.classList.add('selected');
            const role = item.getAttribute('data-role');
            loadUserData(role);
        });
    });

    // 默认加载学生数据
    loadUserData('student');
});
