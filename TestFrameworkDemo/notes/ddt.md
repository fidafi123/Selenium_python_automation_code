### What is Data Driven Testing?

Data Driven Testing (DDT) is a testing approach where test logic remains the same but test data changes.

Instead of writing multiple test cases, the same test method runs multiple times with different input data.

This helps reduce duplication and improves test coverage.

Advantages:

- Reduces duplicate test code

- Increases test coverage

- Makes tests easier to maintain

- Separates test logic from test data

- Makes automation frameworks more scalable

| Decorator | Purpose                               |
| --------- | ------------------------------------- |
| `@ddt`    | Enables data driven testing for class |
| `@data()` | Provides multiple datasets            |
| `@unpack` | Splits tuple values into arguments    |

Example:

    @data(
        ("New Delhi", "Mumbai", "28-03-2026", "1 Stop"),
        ("BLR", "NYC", "28-03-2026", "2 Stops")
    )
    @unpack
    
    def test_search_flights(self, depart_loc, dest_loc, depart_date, stops):

        search_result = self.lp.search_flights(depart_loc, dest_loc, depart_date)
    
        search_result.wait_for_flight_cards()
        search_result.page_scroll()
    
        search_result.filter_flights_by_stop(stops)
    
        cards = search_result.get_flight_cards()
    
        self.utils.assert_stop_filter(cards, stops)

Test Execution:
    
    test_search_flights_1_New_Delhi_Mumbai
    test_search_flights_2_BLR_NYC

#### External Data Sources for DDT :

Test data can come from:

| Source   | Example                     |
|----------|-----------------------------|
| CSV      | login_data.csv              |
| Excel    | testdata.xlsx               |
| JSON     | users.json                  |
| YAML     | config.yaml                 |
| Database | MySQL/Postgres              |
| API      | Fetch test data dynamically |


##### @file_data allows Selenium tests to run using external test data files such as JSON or YAML.

#### 1.  Using JSON: 
    
    @file_data("../testdata/testdata.json")

#### 2. Using YAML:
    
    @file_data("../testdata/testyml.yaml")

Explanation:

@file_data("../testdata/testyml.yaml")

- Reads test data from the YAML file.

- Each dataset in the YAML file will execute the test once.

- The values are passed automatically to the test function parameters.

#### 3. Passing Excel Data to Test using DDT:

We use @data and @unpack decorators.

    @data(*Utils.read_data_from_excel("testdata/testdatax.xlsx", "Sheet1"))
    @unpack
    def test_search_flights(self, depart_loc, des_loc, depart_date, n_stops):

How It Works:
- read_data_from_excel() reads all rows from Excel
- @data(*) sends each row as test input
- @unpack splits the row into variables

Example returned data:

    [
        ['New Delhi', 'Mumbai', '28-03-2026', '1 Stop'],
        ['BLR', 'NYC', '28-03-2026', '2 Stops']
    ]

We use the **openpyxl** library to read test data from an Excel file and pass it to test methods.

    from openpyxl import load_workbook
    def read_data_from_excel(file_name, sheet_name):
        data_list = []
        wb = load_workbook(filename=file_name)
        sh = wb[sheet_name]
    
        row_ct = sh.max_row
        col_ct = sh.max_column
    
        for i in range(2, row_ct + 1):  # skip header row
            row = []
            for j in range(1, col_ct + 1):
                row.append(sh.cell(row=i, column=j).value)
            data_list.append(row)
    
        return data_list

What This Function Does: 

1. Opens the Excel file using load_workbook()
2. the sheet using sheet_name
3. Reads total rows using max_row
4. Reads total columns using max_column
5. Skips the first row (header)
6. Reads each cell value and stores it in a list
7. Returns all rows as a list

#### 4. Using CSV Data in Test: 

Example:

    @data(*Utils.read_data_from_csv("testdata/testdatacsv.csv"))
    @unpack
    def test_search_flights(self, depart_loc, des_loc, depart_date, n_stops):

How it works:
- read_data_from_csv() reads all rows from CSV
- @data(*) sends each row to the test
- @unpack separates row values into variables

Important CSV Rules:
1. Values must be separated by commas.
2. First row should contain headers.
3. Avoid extra spaces.
4. Ensure correct date format for tests.