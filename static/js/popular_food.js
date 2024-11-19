let slideIndex = 0; // Initialize the index to 0
let timer = null; // Storage timer

let images = [
    "../static/images/food1.png",
    "../static/images/food2.png",
    "../static/images/food3.png"
];

let description = [
    "Fish 10$",
    "Pork soup 3$",
    "Pending 2$"
]

function showSlides() {
    let slide = document.getElementById("food-image");
    let food_slide = document.getElementById("food-description")
    slideIndex++
    if (slideIndex >= images.length) { // Use>=to ensure that the index does not exceed the length of the array
        slideIndex = 0 // Reset to 0 instead of 1
    }
    slide.src = images[slideIndex];
    food_slide.textContent = description[slideIndex]
    resetTimer(); // Reset and restart the timer
}

function plusSlides(n) {
    showSlidesManual(slideIndex += n);
}

function showSlidesManual(n) {
    if (n >= images.length) {
        slideIndex = 0 // If the array length is exceeded, reset to 0
    } else if (n < 0) {
        slideIndex = images.length - 1 // If less than 0, set as the last image
    } else {
        slideIndex = n
    }
    let slide = document.getElementById("food-image")
    let food_slide = document.getElementById("food-description")
    slide.src = images[slideIndex]
    food_slide.textContent = description[slideIndex]
    resetTimer(); // Reset and restart the timer
}

function resetTimer() {
    clearTimeout(timer) // Clear the previous timer
    timer = setTimeout(showSlides, 3000) // Set a new timer
}

// Activate automatic carousel
window.onload = function () {
    showSlidesManual(slideIndex)
    resetTimer()
}
