<h1>🚚 Transit Performance Analysis</h1>

<p>
<strong>Transit Performance Analysis</strong> is a data analytics project built using
<strong>Python</strong> and <strong>Pandas</strong> to evaluate courier shipment transit efficiency
across a logistics network.
The project focuses on data exploration, event-level analysis, metric computation,
and generation of business-ready performance reports.
</p>

<hr>

<h2>🎯 Project Objective</h2>
<p>
The objective of this project is to analyze shipment tracking data and measure
<strong>transit performance</strong>, <strong>facility utilization</strong>, and
<strong>delivery effectiveness</strong>.
It emphasizes clean data processing, edge-case handling, and meaningful analytics outputs.
</p>

<hr>

<h2>🧠 Key Features</h2>
<ul>
  <li>Parsing and exploration of nested JSON shipment data</li>
  <li>Flattening shipment-level and event-level information</li>
  <li>Computation of transit time and facility touchpoints</li>
  <li>Inter-facility transit time analysis</li>
  <li>Delivery attempt and first-attempt success metrics</li>
  <li>Generation of shipment-level and network-level CSV reports</li>
</ul>

<hr>

<h2>🚀 Tech Stack</h2>
<ul>
  <li><strong>Python</strong> – Core programming language</li>
  <li><strong>Pandas</strong> – Data manipulation and aggregation</li>
  <li><strong>JSON</strong> – Input data format</li>
  <li><strong>Datetime</strong> – Timestamp processing</li>
  <li><strong>Git & GitHub</strong> – Version control</li>
</ul>

<hr>

<h2>📁 Project Structure</h2>

<pre>
transit-performance-analysis/
│
├── analysis.py                     # Main analysis script
├── README.md                       # Project documentation
│
├── data/
│   └── Swift_Assignment_Dataset.json   # Input dataset (not committed)
│
└── output/
    ├── transit_performance_detailed.csv
    └── transit_performance_summary.csv
</pre>

<hr>

<h2>🛠️ Installation</h2>

<ol>
  <li><strong>Clone the repository</strong></li>
</ol>

<pre>
git clone https://github.com/sohampowar/transit-performance-analysis.git
cd transit-performance-analysis
</pre>

<ol start="2">
  <li><strong>Install dependencies</strong></li>
</ol>

<pre>
pip install pandas
</pre>

<hr>

<h2>💻 Run the Project Locally</h2>

<pre>
python analysis.py
</pre>

<p>
After execution, the generated CSV files will be available inside the
<code>output/</code> directory.
</p>

<hr>

<h2>📊 Output Files</h2>

<h3>1️⃣ Detailed Transit Report</h3>
<p>
<strong>File:</strong> transit_performance_detailed.csv
</p>
<ul>
  <li>One row per shipment</li>
  <li>Transit duration and facility metrics</li>
  <li>Delivery attempt and success indicators</li>
</ul>

<h3>2️⃣ Network Performance Summary</h3>
<p>
<strong>File:</strong> transit_performance_summary.csv
</p>
<ul>
  <li>Overall transit time statistics</li>
  <li>Facility utilization metrics</li>
  <li>Delivery performance indicators</li>
</ul>

<hr>

<h2>🧪 Edge Case Handling</h2>
<ul>
  <li>Missing or null fields</li>
  <li>Multiple timestamp formats ($numberLong and ISO)</li>
  <li>Duplicate events</li>
  <li>Incomplete shipment event sequences</li>
  <li>Missing address information</li>
  <li>Empty or missing events arrays</li>
</ul>

<hr>

<h2>📝 Future Enhancements</h2>
<ul>
  <li>Visualization dashboards for transit metrics</li>
  <li>Service-level SLA analysis</li>
  <li>Integration with live shipment tracking APIs</li>
  <li>Performance comparison across carriers</li>
</ul>

<hr>

<h2>⚠️ Disclaimer</h2>
<p>
This project is developed for <strong>learning and assessment purposes only</strong>.
The analysis is based on sample logistics data and should not be considered
production decision-making software.
</p>

<hr>

<h2>👨‍💻 Author</h2>
<p>
<strong>Soham Powar</strong><br>
 Data Analytics 
</p>

<hr>

<h2>📄 License</h2>
<p>
This project is currently unlicensed.
You may add an MIT License if open-source usage is intended.
</p>
