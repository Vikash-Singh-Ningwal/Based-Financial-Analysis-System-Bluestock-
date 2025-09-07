async function fetchCompanyData(companyId) {
  try {
    // ✅ use relative URL so it works locally and on deployment
    const response = await fetch(`/api/company?id=${encodeURIComponent(companyId)}`, { mode: 'cors' });
    if (!response.ok) throw new Error(`HTTP error! status: ${response.status}`);
    const data = await response.json();

    // ✅ ensure pros and cons are always arrays
    data.pros = Array.isArray(data.pros) ? data.pros : [];
    data.cons = Array.isArray(data.cons) ? data.cons : [];

    displayCompanyData(data);
  } catch (error) {
    document.getElementById('companyData').innerHTML =
      `<p class="text-danger">Error fetching company data: ${error.message}</p>`;
    console.error("fetchCompanyData error:", error);
  }
}

function displayCompanyData(data) {
  const container = document.getElementById('companyData');
  if (data.error) {
    container.innerHTML = `<p class="text-danger">${data.error}</p>`;
  } else {
    container.innerHTML = `
      <h3>${data.company_id} Analysis</h3>
      <p><strong>Net Profit Margin:</strong> ${data.net_profit_margin || 0}%</p>
      <p><strong>Operating Cash Flow:</strong> ${data.operating_cash_flow || 0}</p>
      <p><strong>Debt to Equity Ratio:</strong> ${data.debt_to_equity_ratio || 0}</p>

      <h4 class="mt-4"># Generated Using Machine Learning</h4>
      <div class="card01 card p-3 my-2">
        <h5 class="text-success">Pros</h5>
        <ul>${data.pros.map(p => `<li>${p}</li>`).join('')}</ul>
      </div>

      <div class="card02 card p-3 my-2">
        <h5 class="text-danger">Cons</h5>
        <ul>${data.cons.map(c => `<li>${c}</li>`).join('')}</ul>
      </div>
    `;
  }
}

const searchInput = document.getElementById('searchInput');
const searchButton = document.getElementById('searchButton');

searchButton.addEventListener('click', () => {
  const companyId = searchInput.value.trim().toUpperCase();
  if (companyId) fetchCompanyData(companyId);
});

function compareCompanies() {
  document.getElementById('compare').style.display = 'block';
  document.getElementById('compareData').innerHTML = '<p>Comparison feature coming soon...</p>';
}
