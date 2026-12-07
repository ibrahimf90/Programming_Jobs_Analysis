const kpis = [
  { title: "Total Job Postings", value: "785,741" },
  { title: "Job Categories", value: "10" },
  { title: "Jobs with Skills", value: "668,704" },
  { title: "Salary Records", value: "22,003" },
];

const container = document.getElementById("kpi-container");

kpis.forEach((kpi) => {
  const card = document.createElement("div");
  card.className = "kpi-card";

  card.innerHTML = `
        <h3>${kpi.title}</h3>
        <p>${kpi.value}</p>
    `;

  container.appendChild(card);
});
async function loadCategoryChart() {
  const response = await fetch("data/job_category_counts.json");
  const data = await response.json();

  const labels = data.map((row) => row["Job Category"]);
  const values = data.map((row) => Number(row["Total Jobs"]));

  const chartContainer = document.getElementById("category-chart");
  chartContainer.innerHTML = '<canvas id="categoryCanvas"></canvas>';

  new Chart(document.getElementById("categoryCanvas"), {
    type: "bar",
    data: {
      labels: labels,
      datasets: [
        {
          label: "Total Job Postings",
          data: values,
          backgroundColor: "#14213d",
          borderRadius: 6,
        },
      ],
    },
    options: {
      indexAxis: "y",
      responsive: true,
      maintainAspectRatio: true,
      plugins: {
        legend: { display: false },
      },
      scales: {
        x: {
          beginAtZero: true,
          ticks: {
            callback: (value) => value.toLocaleString(),
          },
        },
      },
    },
  });
}

loadCategoryChart();

async function loadSalaryChart() {
  const response = await fetch("data/salary_analysis.json");
  const data = await response.json();

  const labels = data.map((row) => row["Job Category"]);
  const average = data.map((row) => Number(row["Average Salary"]));
  const median = data.map((row) => Number(row["Median Salary"]));

  new Chart(document.getElementById("salaryCanvas"), {
    type: "bar",
    data: {
      labels: labels,
      datasets: [
        {
          label: "Average Salary",
          data: average,
          backgroundColor: "#14213d",
          borderRadius: 5,
        },
        {
          label: "Median Salary",
          data: median,
          backgroundColor: "#7895b2",
          borderRadius: 5,
        },
      ],
    },
    options: {
      indexAxis: "y",
      responsive: true,
      scales: {
        x: {
          beginAtZero: true,
          ticks: {
            callback: (value) => value.toLocaleString(),
          },
        },
      },
    },
  });
}

loadSalaryChart();

async function loadSkillsChart() {
  const response = await fetch("data/top_skills.json");
  const data = await response.json();

  const top10 = data.slice(0, 10);

  const labels = top10.map((row) => row["Skill"]);
  const values = top10.map((row) => Number(row["Job Postings"]));

  new Chart(document.getElementById("skillsCanvas"), {
    type: "bar",
    data: {
      labels: labels,
      datasets: [
        {
          label: "Job Postings",
          data: values,
          backgroundColor: "#14213d",
          borderRadius: 5,
        },
      ],
    },
    options: {
      indexAxis: "y",
      responsive: true,
      plugins: {
        legend: { display: false },
      },
      scales: {
        x: {
          beginAtZero: true,
          ticks: {
            callback: (value) => value.toLocaleString(),
          },
        },
      },
    },
  });
}

loadSkillsChart();

async function loadWorkChart() {
  const response = await fetch("data/remote_work.json");
  const data = await response.json();

  const labels = data.map((row) =>
    row["Work From Home"] === "True" ? "Remote" : "Not Remote",
  );

  const values = data.map((row) => Number(row["Job Postings"]));

  new Chart(document.getElementById("workCanvas"), {
    type: "pie",
    data: {
      labels: labels,
      datasets: [
        {
          data: values,
          backgroundColor: ["#7895b2", "#14213d"],
          borderWidth: 2,
          borderColor: "#ffffff",
        },
      ],
    },
    options: {
      responsive: true,
      plugins: {
        legend: {
          position: "bottom",
        },
        tooltip: {
          callbacks: {
            label: function (context) {
              const total = values.reduce((a, b) => a + b, 0);
              const percentage = ((context.raw / total) * 100).toFixed(1);
              return `${context.label}: ${context.raw.toLocaleString()} (${percentage}%)`;
            },
          },
        },
      },
    },
  });
}

loadWorkChart();

async function loadScheduleChart() {
  const response = await fetch("data/job_schedule_types.json");
  const data = await response.json();

  const top10 = data.slice(0, 10);

  const labels = top10.map((row) => row["Schedule Type"]);
  const values = top10.map((row) => Number(row["Job Postings"]));

  new Chart(document.getElementById("scheduleCanvas"), {
    type: "bar",
    data: {
      labels: labels,
      datasets: [
        {
          label: "Job Postings",
          data: values,
          backgroundColor: "#14213d",
          borderRadius: 5,
        },
      ],
    },
    options: {
      indexAxis: "y",
      responsive: true,
      plugins: {
        legend: { display: false },
      },
      scales: {
        x: {
          type: "logarithmic",
          ticks: {
            maxTicksLimit: 6,
            callback: (value) => {
              if (value >= 1000000) return value / 1000000 + "M";
              if (value >= 1000) return value / 1000 + "K";
              return value;
            },
          },
        },
      },
    },
  });
}

loadScheduleChart();
