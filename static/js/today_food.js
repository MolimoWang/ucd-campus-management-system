let today_slideIndex = 0; // 将索引初始化为0
let today_timer = null; // 存储定时器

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
    if (today_slideIndex >= today_images.length) { // 使用 >= 确保索引不超过数组长度
        today_slideIndex = 0 // 重置为0，而非1
    }
    slide.src = today_images[today_slideIndex];
    food_slide.textContent = today_description[today_slideIndex]
    resetTimer(); // 重置并重新启动定时器
}

function plusTodaySlides(n) {
    showSlidesManual(today_slideIndex += n);
}

function showTodaySlidesManual(n) {
    if (n >= today_images.length) {
        today_slideIndex = 0 // 如果超过数组长度，重置为0
    } else if (n < 0) {
        today_slideIndex = today_images.length - 1 // 如果小于0，设置为最后一张图片
    } else {
        today_slideIndex = n
    }
    let slide = document.getElementById("today-food-image")
    let food_slide = document.getElementById("today-food-description")
    slide.src = today_images[today_slideIndex]
    food_slide.textContent = today_description[today_slideIndex]
    resetTimer(); // 重置并重新启动定时器
}

function resetTimer() {
    clearTimeout(today_timer) // 清除之前的定时器
    today_timer = setTimeout(showTodaySlides, 3000) // 设置新的定时器
}

// 启动自动轮播
window.onload = function () {
    showTodaySlidesManual(today_slideIndex)
    resetTimer()
}
