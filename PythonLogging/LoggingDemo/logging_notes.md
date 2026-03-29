# Python Logging

Logging is used to track events while a program runs.

Advantages:
- Helps debugging
- Stores execution details
- Better than print()

Basic Example:

    import logging
    
    logging.basicConfig(
        filename="test.log",
        level=logging.INFO,
        format = '%(asctime)s - %(name)s - %(levelname)s : %(message)s', datefmt='%d-%b-%y %H:%M:%S %p'
    )
    
    logging.info("Test started")

### Log Levels:
- DEBUG : Detailed information for diagnosing problems.
- INFO : Confirms things are working as expected.
- WARNING : Indicates unexpected issues or potential future problems
- ERROR : A serious problem that prevents a function from running.
- CRITICAL : A severe error that may stop the program from running.

####  filemode in logging.basicConfig()

w → write

    - rewrites the log file
    - previous logs are deleted

a → append

    - adds logs to the existing file
    - previous logs are preserved

source : https://docs.python.org/3/library/logging.html#logrecord-attributes

#### format
- %(asctime)s   → Time when log was created
- %(name)s      → Logger name
- %(levelname)s → Log level ( ('DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL').
- %(message)s   → Log message
- datefmt       → Controls time format

### Python Custom Logger
##### Logger : 
Creates the log object that is used to generate log messages.

Purpose:
- Identifies the source of the logs.

- Different modules can use different logger names.

Example:


    logger = logging.getLogger("sample_logger")
to get the class name: 

    logger = logging.getLogger(LoggerDemo.__name__)

#### Log Level : 

Controls which log messages will be recorded.

Example:
    
    logger.setLevel(logging.DEBUG)

Meaning:

- If level is DEBUG → all logs are recorded.

- If level is WARNING → only WARNING, ERROR, CRITICAL are recorded.

#### Handler : 

Decides where the logs should go.

Types used in this code:
- Console Handler : Displays logs in the terminal / console.

    
    ch = logging.StreamHandler()

- File Handler : Stores logs in a log file.

    
    fh = logging.FileHandler("../sample_logger.log")

#### Formatter : 
Controls how the logs appear.

#### Date Format : 

Used to control the timestamp format.

#### Attach Formatter to Handler :
Defines how logs should look in console and file.

    ch.setFormatter(formatter)
    fh.setFormatter(formatter)

#### Attach Handler to Logger : 
Logger sends logs to console and file.

    logger.addHandler(ch)
    logger.addHandler(fh)

#### Logging Methods :
Used to generate logs.

    logger.debug()
    logger.info()
    logger.warning()
    logger.error()
    logger.critical()

Example : 
    
    logger.error("error log statement")

#### Flow of Logging : 
    
    Create Logger
          ↓
    Set Log Level
          ↓
    Create Handlers
          ↓
    Create Formatter
          ↓
    Attach Formatter to Handlers
          ↓
    Attach Handlers to Logger
          ↓
    Write Log Messages


