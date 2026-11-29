<h1>BudgetBuddy AI</h1>
<p>BudgetBuddy is a web-based personal finance application made with university students in mind to help manage their spending and make more informed budgeting decisions.</p>
<p>The application allows users to record their expenses, analyse spending patterns, track progress against a monthly budget, generate spending forecasts and receiver AI-generated budgeting advice.</p>

<h1>Technologies Used</h1>
<ul>
    <li>Python</li>
    <li>Flask</li>
    <li>SQLite</li>
    <li>HTML</li>
    <li>CSS</li>
    <li>OpenRouter API</li>
    <li>NVIDIA Nemotron 3 Ultra - Free Version</li>
</ul>

<h1>Project Structure</h1>
<ul>
    <li>AI: AI coach integration and recommendation generation.</li>
    <li>Analysis: Spending analytical calculations.</li>
    <li>Budgeting: Budget management and remaining budget calculations.</li>
    <li>Database: Database connection and setup.</li>
    <li>Expenses: Expense storage and retrieval.</li>
    <li>Forecast: Spending forecasting and budget status calculations.</li>
    <li>Templates: UI templates (HTML + CSS)</li>
    <li>Tests: Automated unit tests.</li>
</ul>

<h1>Installation + Running of BudgetBuddy</h1>
<p>Install all project dependencies using: pip install -r requirements.txt .</p>
<p>Run the Flask application using: python app.py</p>
<p>Open the application in a browser by clicking the link in terminal that looks like this: http://127.0.0.1:5000 </p>
<p>Execute all automated tests using: pytest</p>
<p>Please give AI coach between 5/10 seconds to output a response. As a free version of the API is being used for this assignment, the speed it runs at is slower than expected.</p>

<h1>Current Limitations</h1>
<p>My application is currently a functional prototype and therefore does have several limitations:</p>
<ul>
    <li>The application is designed for a single user only.</li>
    <li>The monthly budget values are currently fixed rather than user configurable.</li>
    <li>Forecasting uses a simplified calculation method.</li>
    <li>Data visualisations and spending charts have not yet been implemented.</li>
    <li>SQLite is used instead of a production-scale database.</li>
    <li>Error handling and validation are more limited than what is usually expected.</li>
</ul>
<p>These limitations are planned to be addressed in Deliverable 3.</p>

<h1>Generative AI Use Declaration</h1>
<p>Microsoft Copilot was used to assist with debugging and resolving code issues, help implement my OpenRouter API, assist with the CSS and Jinga elements of my user interface and provided suggestions regarding my project structure.</p>
