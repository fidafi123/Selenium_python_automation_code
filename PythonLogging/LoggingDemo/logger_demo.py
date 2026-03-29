import logging
class LoggerDemo:
    def sample_logger(self):
        # create logger
        logger = logging.getLogger(LoggerDemo.__name__)
        logger.setLevel(logging.DEBUG)
        # create console handler or file handler and set the log level
        ch = logging.StreamHandler()
        fh = logging.FileHandler("../sample_logger.log")
        # create formatter - how you want your logs to be formatted
        formatter1 = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        formatter2 = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s', datefmt='%d-%b-%y %H:%M:%S %p')
        # add formatter to console or file handler
        ch.setFormatter(formatter1)
        fh.setFormatter(formatter2)
        # add console or file handler to logger
        logger.addHandler(ch)
        logger.addHandler(fh)
        # application code - log messages
        logger.debug("debug log statement")
        logger.info("info log statement")
        logger.warning("warn log statement")
        logger.error("error log statement")
        logger.critical("critical log statement")


ld = LoggerDemo()
ld.sample_logger()



