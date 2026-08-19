import asyncio
from pathlib import Path
from urllib.parse import urlparse

import aiohttp
from bs4 import BeautifulSoup


URL = "https://www.python.org"
DEFAULT_DEPTH = 3
OUT_FILE = Path(__file__).parent / "links.txt"


def get_hrefs(html: str) -> set[str]:
    """Получение всех уникальных ссылок из html"""

    hrefs: set[str] = set()

    soup = BeautifulSoup(html, features="html.parser")
    for tag in soup.find_all("a"):
        href = tag.get("href")
        if href:
            hrefs.add(href)

    return hrefs
    

def get_external_hrefs(hrefs: set[str], page_url: str) -> set[str]:
    """Получить внешние ссылки"""

    page_domain = urlparse(page_url).netloc.lower()
    external_hrefs: set[str] = set()

    for href in hrefs:
        parsed = urlparse(href)
        if not parsed.netloc:
            continue
        if parsed.scheme not in {"http", "https"}:
            continue
        if parsed.netloc.lower() == page_domain:
            continue
        external_hrefs.add(href)

    return external_hrefs


async def fetch_html(client: aiohttp.ClientSession, url: str, semaphore: asyncio.Semaphore) -> str:
    """Запросить html по url"""

    async with semaphore:
        async with client.get(url) as response:
            return await response.text()


async def crawl(client: aiohttp.ClientSession, 
                url: str, 
                max_depth: int, 
                found: set[str], 
                visited: set[str], 
                semaphore: asyncio.Semaphore) -> None:
    """Рекурсивный обход по внешним ссылкам страницы"""

    if max_depth == 0 or url in visited:
        return

    visited.add(url)

    try:
        html = await fetch_html(client, url, semaphore)
    except Exception:
        return

    external_hrefs = get_external_hrefs(get_hrefs(html), url)
    found.update(external_hrefs)

    corroutines = [crawl(client, href, max_depth-1, found, visited, semaphore) for href in external_hrefs]    
    if corroutines:
        await asyncio.gather(*corroutines)


async def run_crawler(start_url: str, max_depth: int = DEFAULT_DEPTH) -> set[str]:
    """Запуск краулера"""

    found: set[str] = set()
    visited: set[str] = set()
    semaphore = asyncio.Semaphore(10)
    
    async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(15)) as client:
        await crawl(client, start_url, max_depth, found, visited, semaphore)

    return found


def save_links(links: set[str], path: Path = OUT_FILE) -> None:
    with path.open("w", encoding="utf-8") as file:
        for link in sorted(links):
            file.write(link + "\n")


def main():
    res = asyncio.run(run_crawler(URL, 3))
    save_links(res)


if __name__ == "__main__":
    main()