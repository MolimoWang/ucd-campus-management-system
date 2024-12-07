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
});
