### 1. What is the Root Logger :

The root logger is the top-level logger in the logging hierarchy.

All other loggers are children of the root logger.

Example hierarchy:

    Root Logger
    ├── TestLogger
    ├── Utils
    └── SearchFlightsResultsPage

If a logger does not have its own handler, it sends the log message up to the root logger.

### 2. How to Access the Root Logger : 
    logging.getLogger()

Example

    import logging
    root_logger = logging.getLogger()

Notice there is no name passed

### 3. Difference Between Named Logger and Root Logger : 
#### Named Logger : 
    logger = logging.getLogger("Utils")

This creates a specific logger for that module/class.

#### Root Logger : 

    root_logger = logging.getLogger()

This is the main logger for the entire application.

If every file creates a handler like this:

    logging.FileHandler("automation.log", mode="w")

the file may get overwritten multiple times.

Instead, we do:

    Root Logger
        └── FileHandler (created once)

Then all loggers use the same file handler.

✅ In Selenium frameworks, the common pattern is:

- Root logger → holds FileHandler

- Named loggers → used by tests, page objects, utilities

This ensures one log file for the whole test run.