const button = document.getElementById ('yearlyBtn')

button.addEventListener('click', function() {

    const rent = Number(button.dataset.rent);

    const yearlyRent = rent * 12;

    document.getElementById('yearlyResult').innerText = "Yearly Rent: ₹" + yearlyRent;
});