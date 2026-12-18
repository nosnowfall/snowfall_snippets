import logging

def main():
    
    return None

if __name__ == "__main__":
    logging.basicConfig(
        level = logging.WARNING,
        format = '%(asctime)s.%(msecs)03d %(levelname)s: %(message)s',
        datefmt = '%Y-%m-%d %H:%M:%S',
        encoding = 'utf-8'
    )
    logger = logging.getLogger(__name__)
    logger.setLevel(logging.INFO)
    logger.info('Logging initialized')
    try:
        main()
    except Exception as e:
        logging.warning(f'Execution failed with error: {repr(e)}')
        exit()
