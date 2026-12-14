<h1>BudgetBuddy AI</h1>
BudgetBuddy is a web-based personal finance application made with university students in mind to help manage their spending and make more informed budgeting decisions.
The application allows users to record their expenses, analyse spending patterns, track progress against a monthly budget, generate spending forecasts and receiver AI-generated budgeting advice.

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
<p>Run the Flask application using: python app.py .</p>
<p>Open the application in a browser by clicking the link in terminal that looks like this: http://127.0.0.1:5000 </p>

<h1>AI Coach Configuration</h1>
<p>The AI Coach uses OpenRouter and NVIDEA Nemotron to generate budgeting recommendations.</p>
<p>As API credentials cannot be included in the repository, please use the following instructions to enable AI functionality:</p>
<ol>
<li>Create an account at Openrouter using this link: https://openrouter.ai/</li>
<li>Generate an Openrouter API key.</li>
<li>Create a file named ".env" in the project root directory.</li>
<li>Use the example layout in ".env.example" to add your key</li>
<li>Restart the application.</li></ol>
<p>Please allow approximately 5-10 seconds for AI responses to be generated. the project currently uses the free NVIDEA Nemotron model, which can sometimes respond slower</p>

<h1>Running Automated Tests</h1>
Execute all automated tests using: "pytest" in the terminal
<p>The automated test suite currently contains eleven tests covering:</p>
<ul>
<li>Expense Services</li>
<li>Analysis Service</li>
<li>Budget Service</li>
<li>Forecast Service</li>
<li>AI Functionality</li></ul>

<h1>Current Limitations</h1>
<p>My application is currently a functional prototype and therefore does have several limitations:</p>
<ul>
    <li>The application is designed for a single user only.</li>
    <li>Forecasting uses a simplified calculation method.</li>
    <li>Data visualisations and spending charts have not yet been implemented.</li>
    <li>SQLite is used instead of a production-scale database.</li>
    <li>AI recommendations depend on the availability of the OpenRouter service and selected AI model.</li>
    <li>User authentication has not yet been implemented.</li>
</ul>

<h1>GitHub</h1>
<p>All commits and pulls can be viewed on the Github page: https://github.com/MOFlynn1233/IS3329_BudgetBuddy</p>

<h1>Generative AI Use Declaration</h1>
<p>Microsoft Copilot was used to assist with debugging and resolving code issues, help implement my OpenRouter API, assist with the CSS and Jinga elements of my user interface and provided suggestions regarding my project structure.</p>
