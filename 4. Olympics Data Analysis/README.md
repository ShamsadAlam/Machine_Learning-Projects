# 🏅 Olympics Data Analysis Dashboard

An interactive **Olympics Data Analysis Dashboard** built with Python and Streamlit. The application explores historical Olympic athlete and medal data through interactive tables, charts, filters, and visual summaries.

Users can explore medal tallies by year and country, examine participation trends, compare countries, and view athlete statistics.

## ✨ Features

### 1. Medal Tally

- View the overall medal tally.
- Filter medal results by Olympic year and country.
- View Gold, Silver, Bronze, and total medal counts.
- Explore a country's medal performance across Olympic editions.

### 2. Overall Analysis

- Summary statistics for Olympic editions, host cities, sports, events, nations, and athletes.
- Participating nations over time.
- Number of events over time.
- Athlete participation over time.
- Sports-and-years event heatmap.
- Top 15 successful athletes, with an option to filter by sport.

### 3. Country-wise Analysis

- Select a country to explore its Olympic performance.
- View its medal progression over the years.
- View its Gold, Silver, and Bronze distribution.
- Explore sports participation.
- View its most successful athletes.

### 4. Athlete-wise Analysis

- Athlete age distribution.
- Height-versus-weight analysis.
- Male and female participation distribution.
- Medal distribution by gender.
- Top successful athletes.

## 🖥️ Dashboard Screenshots

### Project folder structure

![Project folder structure](Images/folder_structure.png)

### Medal tally

![Medal tally dashboard](Images/image1.png)

### Overall analysis

![Overall analysis dashboard](Images/image2.png)

### Events and athlete trends

![Events and athlete trends](Images/image3.png)

### Events heatmap

![Events heatmap](Images/image4.png)

### Country-wise medal progression

![Country-wise analysis](Images/image5.png)

### Country medal distribution

![Country medal distribution](Images/image6.png)

### Sports participation

![Sports participation](Images/image7.png)

### Medal distribution by gender

![Medal distribution by gender](Images/image8.png)

### Athlete age distribution

![Athlete age distribution](Images/image9.png)

### Height versus weight

![Height versus weight analysis](Images/image10.png)

## 🧰 Tech Stack

- **Python** – application and data-processing logic
- **Streamlit** – interactive dashboard
- **Pandas** – data cleaning, transformation, grouping, and aggregation
- **NumPy** – numerical operations
- **Plotly Express** – interactive charts
- **Matplotlib** and **Seaborn** – heatmap visualization

## 📁 Project Structure

```text
Olympics_Analysis/
│
├── app.py                  # Streamlit application and dashboard UI
├── helper.py               # Data analysis and aggregation functions
├── preprocessor.py         # Dataset loading and preprocessing
│
├── athlete_events.csv      # Olympic athlete/event dataset
├── noc_regions.csv         # NOC-to-country/region mapping dataset
│
├── Images/
│   ├── folder_structure.png
│   ├── image1.png
│   ├── image2.png
│   ├── image3.png
│   ├── image4.png
│   ├── image5.png
│   ├── image6.png
│   ├── image7.png
│   ├── image8.png
│   ├── image9.png
│   └── image10.png
│
├── requirements.txt        # Python dependencies
└── README.md               # Project documentation
```

> Keep the two CSV files in the project root directory, alongside `app.py`, `helper.py`, and `preprocessor.py`. The screenshot Images should remain inside the `Images/` directory so that the README image links work on GitHub.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/ShamsadAlam/Machine_Learning-Projects.git
cd Olympics_Analysis
```

Replace the repository URL and directory name with your actual GitHub repository details.

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**macOS / Linux**

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add the datasets

Place these files in the project root:

- `athlete_events.csv`
- `noc_regions.csv`

The application expects these filenames and relative paths in `preprocessor.py`.

### 5. Run the Streamlit application

```bash
streamlit run app.py
```

Streamlit will display a local URL in the terminal, usually:

```text
http://localhost:8501
```

Open that address in your browser to use the dashboard.

## 📦 requirements.txt

Create a `requirements.txt` file with:

```text
streamlit
pandas
numpy
plotly
matplotlib
seaborn
```

Install all dependencies with:

```bash
pip install -r requirements.txt
```

## 📊 Data Processing

The project is organized into three main Python files:

| File              | Responsibility                                                                                                      |
| ----------------- | ------------------------------------------------------------------------------------------------------------------- |
| `preprocessor.py` | Loads the CSV files, merges NOC region information, removes duplicate rows, and creates medal indicator columns.    |
| `helper.py`       | Contains reusable functions for medal tallies, filtering, year-wise trends, country analysis, and athlete analysis. |
| `app.py`          | Builds the Streamlit interface, handles user selections, and displays tables and visualizations.                    |

## 📝 Notes

- The application uses the historical Olympic dataset supplied as `athlete_events.csv` and the NOC mapping supplied as `noc_regions.csv`.
- Medal counting removes duplicate team-event-medal records in relevant aggregations to reduce repeated counting of team medals.
- Results depend on the contents and schema of the supplied CSV files.
- Make sure the dataset files are available locally before starting the application.

## 👤 Author

**Shamsad Alam**

- GitHub: [ShamsadAlam](https://github.com/ShamsadAlam)
- LinkedIn: [Shamsad Alam](https://www.linkedin.com/in/shamsadalam7084/)

---

⭐ If you find this project useful, consider giving the repository a star.
