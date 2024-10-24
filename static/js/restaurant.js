let slideIndex = 0; // 将索引初始化为0
let timer = null; // 存储定时器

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
    if (slideIndex >= images.length) { // 使用 >= 确保索引不超过数组长度
        slideIndex = 0 // 重置为0，而非1
    }
    slide.src = images[slideIndex];
    food_slide.textContent = description[slideIndex]
    resetTimer(); // 重置并重新启动定时器
}

function plusSlides(n) {
    showSlidesManual(slideIndex += n);
}

function showSlidesManual(n) {
    if (n >= images.length) {
        slideIndex = 0 // 如果超过数组长度，重置为0
    } else if (n < 0) {
        slideIndex = images.length - 1 // 如果小于0，设置为最后一张图片
    } else {
        slideIndex = n
    }
    let slide = document.getElementById("food-image")
    let food_slide = document.getElementById("food-description")
    slide.src = images[slideIndex]
    food_slide.textContent = description[slideIndex]
    resetTimer(); // 重置并重新启动定时器
}

function resetTimer() {
    clearTimeout(timer) // 清除之前的定时器
    timer = setTimeout(showSlides, 3000) // 设置新的定时器
}

// 启动自动轮播
window.onload = function () {
    showSlidesManual(slideIndex)
    resetTimer()
}
