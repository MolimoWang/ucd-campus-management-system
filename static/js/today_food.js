let today_slideIndex = 0; // Initialize the index to 0
let today_timer = null; // Storage timer

let today_images = [
    "../static/images/food4.png",
    "../static/images/food5.png",
];

let today_description = [
    "Chicken 5$",
    "Pend 8$"
]

function showTodaySlides() {
    let slide = document.getElementById("today-food-image");
    let food_slide = document.getElementById("today-food-description")
    today_slideIndex++
    if (today_slideIndex >= today_images.length) { // Use>=to ensure that the index does not exceed the length of the array
        today_slideIndex = 0 // Reset to 0 instead of 1
    }
    slide.src = today_images[today_slideIndex];
    food_slide.textContent = today_description[today_slideIndex]
    resetTimer(); // Reset and restart the timer
}

function plusTodaySlides(n) {
    showSlidesManual(today_slideIndex += n);
}

function showTodaySlidesManual(n) {
    if (n >= today_images.length) {
        today_slideIndex = 0 // If the array length is exceeded, reset to 0
    } else if (n < 0) {
        today_slideIndex = today_images.length - 1 // If less than 0, set as the last image
    } else {
        today_slideIndex = n
    }
    let slide = document.getElementById("today-food-image")
    let food_slide = document.getElementById("today-food-description")
    slide.src = today_images[today_slideIndex]
    food_slide.textContent = today_description[today_slideIndex]
    resetTimer(); // Reset and restart the timer
}

function resetTimer() {
    clearTimeout(today_timer) // Clear the previous timer
    today_timer = setTimeout(showTodaySlides, 3000) // Set a new timer
}

// Activate automatic carousel
window.onload = function () {
    showTodaySlidesManual(today_slideIndex)
    resetTimer()
}
