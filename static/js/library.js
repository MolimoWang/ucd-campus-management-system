document.addEventListener('DOMContentLoaded', function () {
    // Function to fetch and display exam papers
    function fetchExampapers(filter = '', page = 1) {
        const url = `/librarian_main/api/exampapers?filter=${filter}&page=${page}`;  // Corrected URL
        console.log("Request URL:", url);  // Log the request URL to check

        fetch(url)
            .then(response => response.json())
            .then(data => {
                const paperList = document.getElementById('exam-paper-list');
                paperList.innerHTML = '';  // Clear current list

                // Add each paper to the list
                data.papers.forEach(paper => {
                    const li = document.createElement('li');
                    const a = document.createElement('a');
                    a.href = `/librarian_main/exampaper_detail/${paper.id}`;  // Link to the exam paper details page
                    a.textContent = `${paper.title} (${paper.year})`;
                    li.appendChild(a);
                    paperList.appendChild(li);
                });

                // Handle pagination
                handlePagination(data);
            })
            .catch(error => {
                console.error("Error fetching papers:", error);
            });
    }

    // Function to handle pagination buttons
    function handlePagination(data) {
        const paginationContainer = document.getElementById('pagination');
        paginationContainer.innerHTML = '';  // Clear current pagination

        // Previous button
        if (data.has_prev) {
            const prevButton = document.createElement('button');
            prevButton.textContent = 'Previous';
            prevButton.onclick = () => fetchExampapers('', data.prev_page);  // Go to the previous page
            paginationContainer.appendChild(prevButton);
        }

        // Next button
        if (data.has_next) {
            const nextButton = document.createElement('button');
            nextButton.textContent = 'Next';
            nextButton.onclick = () => fetchExampapers('', data.next_page);  // Go to the next page
            paginationContainer.appendChild(nextButton);
        }
    }

    // Initial fetch of all exam papers (without filter)
    fetchExampapers();

    // Filter links
    const filterLinks = document.querySelectorAll('.filter-link');
    filterLinks.forEach(link => {
        link.addEventListener('click', function () {
            const filter = this.getAttribute('data-filter');
            fetchExampapers(filter);  // Fetch with the selected filter
        });
    });

    // Function to fetch and display books (with pagination)
    function fetchBooks(page = 1, typeId = null) {
        const url = typeId ? `/librarian_main/api/books/${typeId}?page=${page}` : `/librarian_main/api/books?page=${page}`;
        console.log("Request URL:", url);  // Log the request URL to check

        fetch(url)
            .then(response => response.json())
            .then(data => {
                const bookList = document.getElementById('book-list');
                bookList.innerHTML = '';  // Clear current book list

                // Check if there are any books
                if (data.books.length === 0) {
                    bookList.innerHTML = '<li>No books found</li>';  // If no books, show a message
                } else {
                   // Add each book to the list with a clickable link
                    data.books.forEach(book => {
                        const li = document.createElement('li');
                        const a = document.createElement('a');
                        a.href = `/librarian_main/book_detail/${book.id}`;  // Link to the book detail page
                        a.textContent = `${book.title} by ${book.author}`;
                        li.appendChild(a);
                        bookList.appendChild(li);
                    });
                }

                // Handle pagination
                handlePagination(data, typeId);
            })
            .catch(error => {
                console.error("Error fetching books:", error);
            });
    }

    // Function to handle pagination buttons
    function handlePagination(data, typeId) {
        const paginationContainer = document.getElementById('pagination');
        paginationContainer.innerHTML = '';  // Clear current pagination

        // Previous button
        if (data.has_prev) {
            const prevButton = document.createElement('button');
            prevButton.textContent = 'Previous';
            prevButton.onclick = () => fetchBooks(data.prev_page, typeId);  // Go to the previous page
            paginationContainer.appendChild(prevButton);
        }

        // Next button
        if (data.has_next) {
            const nextButton = document.createElement('button');
            nextButton.textContent = 'Next';
            nextButton.onclick = () => fetchBooks(data.next_page, typeId);  // Go to the next page
            paginationContainer.appendChild(nextButton);
        }
    }

    // Initial fetch of all books (without filter)
    fetchBooks();

    // Fetch and display book types
    // Fetch and display book types
function fetchBookTypes() {
    const url = '/librarian_main/api/book-types';
    fetch(url)
        .then(response => response.json())
        .then(data => {
            const bookTypesList = document.getElementById('book-types-list');
            bookTypesList.innerHTML = '';  // Clear current list

            data.forEach(bookType => {
                const li = document.createElement('li');
                const span = document.createElement('span');  // Create a span instead of a button
                span.textContent = bookType.type_name;
                span.style.cursor = 'pointer';  // Make it look clickable
                span.style.color = '#4CAF50';  // Green color for text
                span.style.fontSize = '16px';  // Set the font size

                // Add hover effect like the links
                span.addEventListener('mouseover', () => {
                    span.style.textDecoration = 'underline';
                    span.style.color = '#45a049';
                });
                span.addEventListener('mouseout', () => {
                    span.style.textDecoration = 'none';
                    span.style.color = '#4CAF50';
                });

                span.onclick = function () {
                    fetchBooks(1, bookType.id);  // Fetch books of the selected type
                };

                li.appendChild(span);
                bookTypesList.appendChild(li);
            });
        })
        .catch(error => console.error('Error fetching book types:', error));
}


    // Initial fetch of book types
    fetchBookTypes();
});

