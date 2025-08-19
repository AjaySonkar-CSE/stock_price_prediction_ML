async function predict() {
  const stock = document.getElementById("stock").value;
  const period = document.getElementById("period").value;

const res = await fetch("/predict", {
  method: "POST",
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ stock, period })
});

const data = await res.json();
if (res.status !== 200) {
  alert(data.error || "Something went wrong.");
  return;
}



  const ctx = document.getElementById("chart").getContext("2d");

  new Chart(ctx, {
    type: 'line',
    data: {
      labels: [...data.dates, ...data.future_dates],
      datasets: [
        {
          label: "Actual",
          data: [...data.actual, ...Array(data.predicted.length).fill(null)],
          borderColor: "blue",
          borderWidth: 2
        },
        {
          label: "Predicted",
          data: [...Array(data.actual.length).fill(null), ...data.predicted],
          borderColor: "green",
          borderWidth: 2
        },
        {
          label: "EMA",
          data: [...data.ema, ...Array(data.predicted.length).fill(null)],
          borderColor: "orange",
          borderDash: [5, 5],
          borderWidth: 2
        },
        {
          label: "Volume",
          data: [...data.volume, ...Array(data.predicted.length).fill(null)],
          borderColor: "gray",
          borderWidth: 1
        }
      ]
    },
    options: {
      responsive: true,
      plugins: {
        title: {
          display: true,
          text: `Stock Prediction for ${data.stock}`
        }
      }
    }
  });
}
