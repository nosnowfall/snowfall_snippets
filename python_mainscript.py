import logging

def main():
    
    return None

if __name__ == "__main__":
    logging.basicConfig(
        level = logging.INFO,
        format = '%(asctime)s.%(msecs)03d %(levelname)s: %(message)s',
        datefmt = '%Y-%m-%d %H:%M:%S',
        encoding = 'utf-8'
    )
    logging.debug('Logging initialized')
    try:
        main()
    except Exception as e:
        logging.warning(f'Execution failed with error: {repr(e)}')
        exit()
