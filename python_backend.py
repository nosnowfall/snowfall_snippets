import logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


if __name__ == "__main__":
    logger.warning('This is a backend file, it does nothing by itself')
    exit()
else:
    pass
