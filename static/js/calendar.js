document.addEventListener('DOMContentLoaded', function () {
    let calendarEl = document.getElementById('calendar-container');
    let calendar = new FullCalendar.Calendar(calendarEl, {
        initialView: 'dayGridMonth',
        headerToolbar: {
            left: 'prev,next today',
            center: 'title',
            right: 'dayGridMonth,timeGridWeek,timeGridDay'
        },
        dayCellDidMount: function (args) {
            // Retrieve today's date and format it as' YYYY-MM-DD '
            let today = new Date();
            let todayStr = today.getFullYear() + '-' + String(today.getMonth() + 1).padStart(2, '0') + '-' + String(today.getDate()).padStart(2, '0');

            // Retrieve the date of the cell, also formatted as' YYYY-MM-DD '
            let cellDate = args.date;
            let cellDateStr = cellDate.getFullYear() + '-' + String(cellDate.getMonth() + 1).padStart(2, '0') + '-' + String(cellDate.getDate()).padStart(2, '0');

            // Compare two formatted date strings
            if (cellDateStr === todayStr) {
                args.el.style.backgroundImage = 'linear-gradient(to right, red, pink)';
                args.el.style.color = 'white';
            }
        }
    });
    calendar.render();
});

document.addEventListener('DOMContentLoaded', function () {
    let lastLoginElement = document.querySelector('.last-login');
    let now = new Date();

    let formattedDate = `${now.getFullYear()}-${(now.getMonth() + 1).toString().padStart(2, '0')}-${now.getDate().toString().padStart(2, '0')}`;
    let formattedTime = `${now.getHours().toString().padStart(2, '0')}:${now.getMinutes().toString().padStart(2, '0')}`;

    lastLoginElement.textContent = `Last login: ${formattedDate} ${formattedTime}`;
});