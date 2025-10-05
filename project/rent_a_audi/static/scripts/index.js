flatpickr("#datePicker", {
    dateFormat: "Y-m-d"
});

AOS.init({
    once: true // Ensures animation runs only once
  });
const multiSlider = document.querySelector('.multi-slider');
const slides = document.querySelectorAll('.multi-slide');
const prevBtn = document.querySelector('.prev-btn');
const nextBtn = document.querySelector('.next-btn');

let currentIndex = 0;

// Number of slides visible at a time
const slidesToShow = 2;
const totalSlides = 7;

document.getElementById('searchBtn').addEventListener('click', () => {
    // Get values from input fields
    console.log("clicked");
    const startDate = document.getElementById('startDatePicker').value;
    const endDate = document.getElementById('endDatePicker').value;

    if (!startDate || !endDate) {
        alert("Please select both start and end dates.");
        return;
    }

    const start = new Date(startDate)
    const end = new Date(endDate)

    if (end <= start){
        alert("Datum vraćanja ne može biti prije ili na datum preuzimanja!")
        return;
    }

    // Construct the GET request URL
    console.log(startDate)
    console.log(endDate)
    const searchUrl = `/search?start_date=${encodeURIComponent(startDate)}&end_date=${encodeURIComponent(endDate)}`;

    // Redirect to the search results page
    window.location.href = searchUrl;
});

// Update the slider position
function updateSlider() {
    const slideWidth = slides[0].clientWidth;
    multiSlider.style.transform = `translateX(-${currentIndex * slideWidth}px)`;
}

// Move to the previous set of slides (circular)
prevBtn.addEventListener('click', () => {
    currentIndex = (currentIndex - 1 + totalSlides) % totalSlides;
    updateSlider();
});

// Move to the next set of slides (circular)
nextBtn.addEventListener('click', () => {
    currentIndex = (currentIndex + 1) % totalSlides;
    console.log(currentIndex);

    updateSlider();
});

// Adjust slider position on window resize
window.addEventListener('resize', updateSlider);

