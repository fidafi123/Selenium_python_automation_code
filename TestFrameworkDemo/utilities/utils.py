import inspect
import logging
import csv
from openpyxl.reader.excel import load_workbook


class Utils:
    def __init__(self):
        self.log = Utils.custom_logger(loglevel=logging.INFO)

    def assert_stop_filter(self, cards, expected_stops):
        """
        Validate that all flight cards match the expected stop count.

        expected_stops : int
            0 → Non Stop
            1 → 1 Stop
            2 → 2 Stops
        """

        for index, card in enumerate(cards, start=1):

            stop_text = ""

            try:
                stop_elements = card.find_elements(
                    "xpath",
                    ".//span[contains(text(),'Stop')] | .//p[contains(text(),'Stop')]"
                )

                if stop_elements:
                    stop_text = stop_elements[0].text.strip()

            except Exception as e:
                self.log.warning(f"Unable to read stop info for card {index}: {e}")
                continue

            if not stop_text:
                self.log.info(f"Skipping card {index} (no stop info)")
                continue

            self.log.info(f"Card {index} stop text: {stop_text}")

            # Convert UI text → stop number
            if "Non Stop" in stop_text:
                stop_number = 0
            else:
                try:
                    stop_number = int(stop_text.split()[0])
                except ValueError:
                    self.log.warning(f"Unexpected stop format: {stop_text}")
                    continue

            assert stop_number == expected_stops, \
                f"❌ Card {index}: Expected {expected_stops} stop(s), but found '{stop_text}'"

        self.log.info(f"All flights match {expected_stops} stop filter")

    @staticmethod
    def custom_logger(loglevel=logging.INFO):
        # set class/method name from where its called
        logger_name = inspect.stack()[1][3]
        # create logger
        logger = logging.getLogger(logger_name)
        logger.setLevel(loglevel)
        # create console handler or file handler and set the log level
        # fh = logging.FileHandler("automation.log")
        # # create formatter - how you want your logs to be formatted
        # formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s', datefmt='%Y-%m-%d %H:%M:%S %p')
        # # add formatter to console or file handler
        # fh.setFormatter(formatter)
        # # add console handler to logger
        # logger.addHandler(fh)
        # if not logger.handlers:  # prevent duplicate handlers
        #     fh = logging.FileHandler("automation.log", mode="w")
        #
        #     formatter = logging.Formatter(
        #         '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        #         datefmt='%Y-%m-%d %H:%M:%S %p'
        #     )
        #
        #     fh.setFormatter(formatter)
        #     logger.addHandler(fh)
        # Only create file handler once globally
        root_logger = logging.getLogger()
        if not root_logger.handlers:
            fh = logging.FileHandler("automation.log", mode="w")

            formatter = logging.Formatter(
                "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
                datefmt="%Y-%m-%d %H:%M:%S %p"
            )

            fh.setFormatter(formatter)

            root_logger.addHandler(fh)
        return logger

    def read_data_from_excel(file_name, sheet_name):
        data_list = []
        wb = load_workbook(filename=file_name)
        sh = wb[sheet_name]
        row_ct = sh.max_row
        col_ct = sh.max_column

        for i in range(2, row_ct + 1):
            row = []
            for j in range(1, col_ct + 1):
                row.append(sh.cell(row=i, column=j).value)
            data_list.append(row)

        return data_list

    def read_data_from_csv(filename):
        # Create n empty list
        datalist = []

        # Open csv file
        csv_data = open(filename, "r")

        # Create a csv reader
        reader = csv.reader(csv_data)

        # Skip header
        next(reader)

        # Add csv rows to list
        for rows in reader:
            datalist.append(rows)
        return datalist

