import logging
import random
import threading
import time
from typing import List

TOTAL_PLACES = 100
TOTAL_TICKETS: int = 10
tickets_in_tickets_office = 10
total_tickets_sold = 0

logging.basicConfig(level=logging.DEBUG)
logger: logging.Logger = logging.getLogger(__name__)


class Seller(threading.Thread):

    def __init__(self, semaphore: threading.Semaphore) -> None:
        super().__init__()
        self.sem: threading.Semaphore = semaphore
        self.tickets_sold: int = 0
        logger.info('Seller started work')

    def run(self) -> None:
        global TOTAL_TICKETS, total_tickets_sold, tickets_in_tickets_office
        is_running: bool = True
        while is_running:
            self.random_sleep()
            #потоки спят параллельно, а блокируются только на миллисекунды в момент записи
            #параллельная работа но последовательный доступ к общему ресурсу
            with self.sem:
                if total_tickets_sold >= TOTAL_PLACES:
                    break
                if tickets_in_tickets_office <= 0:
                    continue

                self.tickets_sold += 1
                total_tickets_sold += 1
                tickets_in_tickets_office -= 1
                logger.info(f'{self.name} sold one;  {tickets_in_tickets_office} left')
        logger.info(f'Seller {self.name} sold {self.tickets_sold} tickets')

    def random_sleep(self) -> None:
        time.sleep(random.randint(0, 1))

class ThePrintingPress(threading.Thread):
    def __init__(self, semaphore: threading.Semaphore, len_sellers):
        super().__init__()
        self.semaphore = semaphore
        self.sellers_len = len_sellers

    def run(self):
        global TOTAL_TICKETS, TOTAL_PLACES, tickets_in_tickets_office

        with self.semaphore:
            need_tickets = TOTAL_TICKETS - tickets_in_tickets_office

            tickets_in_tickets_office += need_tickets
            logger.info(f'директор напечатал - {need_tickets} билетов\n'
                        f'билетов в кассе - {tickets_in_tickets_office}\n'
                        f'всего продано билетов - {total_tickets_sold}/100')


def main() -> None:
    semaphore: threading.Semaphore = threading.Semaphore(1)
    sellers: List[Seller] = []

    for _ in range(3):
        seller = Seller(semaphore)
        seller.start()
        sellers.append(seller)

    while total_tickets_sold < TOTAL_PLACES:
        press = ThePrintingPress(semaphore, len(sellers))
        logger.debug('вошли в печатный цикл')
        time.sleep(5)
        if tickets_in_tickets_office <= len(sellers):
            logger.debug('запускам печатную машину')
            press.start()
            press.join()
        continue


    for seller in sellers:
        seller.join()

    logger.debug('потоки завершили работу')


if __name__ == '__main__':
    main()
