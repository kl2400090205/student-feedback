// small front-end code for charts
document.addEventListener('DOMContentLoaded', function () {
  // Chart: average rating by course (admin_dashboard)
  if (typeof courses !== 'undefined' && Array.isArray(courses) && courses.length>0) {
    const ctx = document.getElementById('avgChart');
    if (ctx) {
      new Chart(ctx, {
        type: 'bar',
        data: {
          labels: courses,
          datasets: [{
            label: 'Average Rating',
            data: averages,
            borderRadius: 6,
            backgroundColor: 'rgba(255, 159, 64, 0.9)',
            borderColor: 'rgba(255, 159, 64, 1)',
            borderWidth: 1
          }]
        },
        options: {
          scales: {
            y: { beginAtZero: true, max: 5 }
          },
          plugins: {
            legend: { display: false }
          }
        }
      });
    }
  }
});
