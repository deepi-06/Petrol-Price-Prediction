/* ==========================================
   AI Petrol Price Prediction Dashboard
   script.js - Part 1
========================================== */

document.addEventListener("DOMContentLoaded", function () {

    function updateDateTime() {

        const dateElement = document.getElementById("liveDateTime");

        if (!dateElement) return;

        const now = new Date();

        const options = {
            weekday: "long",
            year: "numeric",
            month: "long",
            day: "numeric"
        };

        const date = now.toLocaleDateString("en-IN", options);
        const time = now.toLocaleTimeString("en-IN");

        dateElement.innerHTML = date + " | " + time;

    }

    updateDateTime();
    setInterval(updateDateTime, 1000);

    document.querySelectorAll(".card").forEach(function(card){
        card.classList.add("fade-in");
    });

    const stateSelect = document.getElementById("stateSelect");
    const citySelect = document.getElementById("citySelect");
    const livePriceForm = document.getElementById("livePriceForm");
    const livePriceLoader = document.getElementById("livePriceLoader");

    if (stateSelect && citySelect) {
        const populateCities = function (selectedState) {
            citySelect.innerHTML = '<option value="">Select City</option>';
            citySelect.disabled = true;

            if (!selectedState || !window.stateCityMap || !window.stateCityMap[selectedState]) {
                return;
            }

            window.stateCityMap[selectedState].forEach(function (city) {
                const option = document.createElement("option");
                option.value = city;
                option.textContent = city;
                citySelect.appendChild(option);
            });

            citySelect.disabled = false;
        };

        if (stateSelect.value) {
            populateCities(stateSelect.value);
        }

        stateSelect.addEventListener("change", function () {
            populateCities(this.value);
        });
    }

    if (livePriceForm && livePriceLoader) {
        livePriceForm.addEventListener("submit", function () {
            livePriceLoader.classList.remove("d-none");
            const submitButton = livePriceForm.querySelector("button[type='submit']");
            if (submitButton) {
                submitButton.disabled = true;
                submitButton.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Loading...';
            }
        });
    }

});

/* ==========================================
   Dark Mode Toggle
========================================== */

function toggleTheme(){

    document.body.classList.toggle("dark-mode");

    const mode = document.body.classList.contains("dark-mode")
        ? "dark"
        : "light";

    localStorage.setItem("theme", mode);

}

/* Load Saved Theme */

window.onload = function(){

    if(localStorage.getItem("theme") === "dark"){

        document.body.classList.add("dark-mode");

    }

};

/* ==========================================
   Scroll To Top Button
========================================== */

const scrollButton = document.createElement("button");

scrollButton.innerHTML = "⬆";

scrollButton.id = "scrollTopBtn";

document.body.appendChild(scrollButton);

scrollButton.style.position = "fixed";
scrollButton.style.bottom = "20px";
scrollButton.style.right = "20px";
scrollButton.style.display = "none";
scrollButton.style.padding = "12px 16px";
scrollButton.style.border = "none";
scrollButton.style.borderRadius = "50%";
scrollButton.style.background = "#0d6efd";
scrollButton.style.color = "white";
scrollButton.style.cursor = "pointer";
scrollButton.style.fontSize = "20px";
scrollButton.style.zIndex = "999";

window.onscroll = function(){

    if(document.documentElement.scrollTop > 200){

        scrollButton.style.display = "block";

    }

    else{

        scrollButton.style.display = "none";

    }

};

scrollButton.onclick = function(){

    window.scrollTo({

        top:0,

        behavior:"smooth"

    });

};

/* ==========================================
   Smooth Scroll for Links
========================================== */

document.querySelectorAll('a[href^="#"]').forEach(anchor=>{

    anchor.addEventListener("click",function(e){

        e.preventDefault();

        const target = document.querySelector(this.getAttribute("href"));

        if(target){

            target.scrollIntoView({

                behavior:"smooth"

            });

        }

    });

});

/* ==========================================
   Page Loader
========================================== */

window.addEventListener("load",function(){

    document.body.style.opacity="1";

});

document.body.style.opacity="0";

document.body.style.transition="opacity .5s";

/* ==========================================
   Console Message
========================================== */

console.log("AI Petrol Price Prediction Dashboard Loaded Successfully");

/* ==========================================
   AI Petrol Price Prediction Dashboard
   script.js - Part 2
========================================== */

/* ==========================================
   Counter Animation
========================================== */

function animateCounters() {

    const counters = document.querySelectorAll("h2");

    counters.forEach(counter => {

        let target = parseFloat(counter.innerText.replace(/[₹,% ]/g, ""));

        if (isNaN(target)) return;

        let count = 0;

        const speed = target / 100;

        const updateCounter = () => {

            if (count < target) {

                count += speed;

                counter.innerHTML = "₹ " + count.toFixed(2);

                requestAnimationFrame(updateCounter);

            } else {

                counter.innerHTML = "₹ " + target.toFixed(2);

            }

        };

        updateCounter();

    });

}

window.addEventListener("load", animateCounters);

/* ==========================================
   Form Validation
========================================== */

const forms = document.querySelectorAll("form");

forms.forEach(form => {

    form.addEventListener("submit", function(e){

        const inputs = form.querySelectorAll("input, select");

        let valid = true;

        inputs.forEach(input => {

            if(input.hasAttribute("required") && input.value.trim() === ""){

                input.style.border = "2px solid red";

                valid = false;

            }

            else{

                input.style.border = "2px solid green";

            }

        });

        if(!valid){

            e.preventDefault();

            alert("Please fill all required fields.");

        }

    });

});

/* ==========================================
   Input Focus Effect
========================================== */

const inputs = document.querySelectorAll("input, select");

inputs.forEach(input => {

    input.addEventListener("focus", function(){

        this.style.boxShadow = "0 0 10px rgba(13,110,253,.3)";

    });

    input.addEventListener("blur", function(){

        this.style.boxShadow = "none";

    });

});

/* ==========================================
   Search Table
========================================== */

const searchBox = document.getElementById("searchInput");

if(searchBox){

    searchBox.addEventListener("keyup", function(){

        let value = this.value.toLowerCase();

        let rows = document.querySelectorAll("tbody tr");

        rows.forEach(row=>{

            row.style.display =

            row.innerText.toLowerCase().includes(value)

            ? ""

            : "none";

        });

    });

}

/* ==========================================
   Auto Refresh Live Price Page
========================================== */

if(window.location.pathname.includes("live")){

    setInterval(function(){

        location.reload();

    },300000);

}

/* ==========================================
   Button Ripple Effect
========================================== */

document.querySelectorAll(".btn").forEach(button=>{

    button.addEventListener("click",function(e){

        let ripple=document.createElement("span");

        ripple.className="ripple";

        this.appendChild(ripple);

        let x=e.clientX-this.offsetLeft;

        let y=e.clientY-this.offsetTop;

        ripple.style.left=x+"px";

        ripple.style.top=y+"px";

        setTimeout(()=>{

            ripple.remove();

        },600);

    });

});

/* ==========================================
   Highlight Active Menu
========================================== */

document.querySelectorAll(".nav-link").forEach(link=>{

    if(link.href===window.location.href){

        link.classList.add("active");

    }

});

/* ==========================================
   Chart Animation
========================================== */

if(typeof Chart!=="undefined"){

    Chart.defaults.animation.duration=1800;

}

/* ==========================================
   Loading Button
========================================== */

document.querySelectorAll("button[type='submit']").forEach(btn=>{

    btn.addEventListener("click",function(){

        if (this.closest("form") && this.closest("form").id === "livePriceForm") {
            return;
        }

        this.innerHTML="Predicting...";

    });

});

/* ==========================================
   Console Message
========================================== */

console.log("script.js Part 2 Loaded");

/* ==========================================
   AI Petrol Price Prediction Dashboard
   script.js - Part 3 (Final)
========================================== */

/* ==========================================
   Toast Notification
========================================== */

function showToast(message, type = "success") {

    const toast = document.createElement("div");

    toast.className = "alert alert-" + type;

    toast.style.position = "fixed";
    toast.style.top = "20px";
    toast.style.right = "20px";
    toast.style.zIndex = "9999";
    toast.style.minWidth = "250px";

    toast.innerHTML = message;

    document.body.appendChild(toast);

    setTimeout(() => {

        toast.remove();

    }, 3000);

}

/* ==========================================
   Welcome Message
========================================== */

window.addEventListener("load", function () {

    showToast("Welcome to AI Petrol Price Prediction Dashboard!");

});

/* ==========================================
   Auto Close Alerts
========================================== */

setTimeout(function () {

    document.querySelectorAll(".alert").forEach(alert => {

        if (!alert.classList.contains("alert-info")) {

            alert.style.display = "none";

        }

    });

}, 5000);

/* ==========================================
   Copy Prediction
========================================== */

function copyPrediction() {

    const prediction = document.querySelector(".display-4");

    if (!prediction) {

        showToast("No prediction available!", "warning");

        return;

    }

    navigator.clipboard.writeText(prediction.innerText);

    showToast("Prediction copied successfully!");

}

/* ==========================================
   Export Table to CSV
========================================== */

function exportTable() {

    const table = document.getElementById("historyTable");

    if (!table) {

        showToast("History table not found!", "danger");

        return;

    }

    let csv = [];

    const rows = table.querySelectorAll("tr");

    rows.forEach(row => {

        let cols = row.querySelectorAll("th,td");

        let data = [];

        cols.forEach(col => {

            data.push(col.innerText);

        });

        csv.push(data.join(","));

    });

    const csvFile = new Blob([csv.join("\n")], {

        type: "text/csv"

    });

    const downloadLink = document.createElement("a");

    downloadLink.download = "fuel_history.csv";

    downloadLink.href = window.URL.createObjectURL(csvFile);

    downloadLink.click();

}

/* ==========================================
   Keyboard Shortcut
========================================== */

document.addEventListener("keydown", function (event) {

    if (event.ctrlKey && event.key === "d") {

        event.preventDefault();

        toggleTheme();

        showToast("Dark Mode Toggled");

    }

});

/* ==========================================
   Session Timer
========================================== */

let seconds = 0;

setInterval(function () {

    seconds++;

    const timer = document.getElementById("sessionTime");

    if (timer) {

        timer.innerHTML = seconds + " sec";

    }

}, 1000);

/* ==========================================
   Progress Bar
========================================== */

window.addEventListener("scroll", function () {

    let winScroll = document.body.scrollTop ||

        document.documentElement.scrollTop;

    let height =

        document.documentElement.scrollHeight -

        document.documentElement.clientHeight;

    let scrolled = (winScroll / height) * 100;

    const progress = document.getElementById("progressBar");

    if (progress) {

        progress.style.width = scrolled + "%";

    }

});

/* ==========================================
   Highlight Current Date
========================================== */

const today = new Date();

const currentDate = document.getElementById("currentDate");

if (currentDate) {

    currentDate.innerHTML = today.toDateString();

}

/* ==========================================
   Prevent Double Form Submission
========================================== */

document.querySelectorAll("form").forEach(form => {

    form.addEventListener("submit", function () {

        const button = form.querySelector("button[type='submit']");

        if (button) {

            button.disabled = true;

            button.innerHTML = "Please Wait...";

        }

    });

});

/* ==========================================
   Developer Console Message
========================================== */

console.log("====================================");
console.log("AI Petrol Price Prediction Dashboard");
console.log("Developed using Flask + ML + Python");
console.log("JavaScript Loaded Successfully");
console.log("====================================");