import logging
import logger_demo

logging.basicConfig(level=logging.DEBUG, filename='../demo_logs.log', filemode='a', format = '%(asctime)s - %(name)s - %(levelname)s : %(message)s', datefmt='%d-%b-%y %H:%M:%S %p')
class DemoLogging1:
    def add_numbers(self, a, b):
        return a + b

    def multiply_numbers(self, a, b):
        return a * b


dl = DemoLogging1()
sum_result = dl.add_numbers(1, 2)
logging.warning("The addition of two numbers is = %s", sum_result)
print(f"The addition of numbers is : ", sum_result)

mult_result = dl.multiply_numbers(1, 2)
logging.debug("debug : The multiplication of two numbers is = %s", mult_result)
logging.info("Info : The multiplication of two numbers is = %s", mult_result)
logging.warning("The multiplication of two numbers is = %s", mult_result)
logging.error("Error : The multiplication of two numbers is = %s", mult_result)
logging.critical("Critical : The multiplication of two numbers is = %s", mult_result)
print(f"The multiplication of numbers is: ", mult_result)