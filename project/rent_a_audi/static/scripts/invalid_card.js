document.getElementById('redirectToRentalBtn').addEventListener('click', () => {
    // Get values from input fields
    console.log("clicked");
    const startDate = document.getElementById('startDate').value;
    const endDate = document.getElementById('endDate').value;
    const carId = document.getElementById('carId').value;

    // Construct the GET request URL
    const searchUrl = `/rent?start_date=${encodeURIComponent(startDate)}&end_date=${encodeURIComponent(endDate)}&car_id=${encodeURIComponent(carId)}`;

    // Redirect to the search results page
    window.location.href = searchUrl;
});