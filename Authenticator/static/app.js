const themeBtn = document.getElementById("themeBtn");

themeBtn.onclick = function () {
    sun.classList.toggle("night");

    const currentTheme = document.documentElement.getAttribute("data-theme");

    if (currentTheme === "dark") {
        document.documentElement.setAttribute("data-theme", "light");
    } else {
        document.documentElement.setAttribute("data-theme", "dark");
    }
}