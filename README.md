# Zonerama API

Unofficial Python library for the Zonerama web library's SOAP API.

## Installation

```bash
pip install zoneramaapi
```

## Usage

```python
from zoneramaapi import ZoneramaClient

with ZoneramaClient() as client:
    client.login("username", "password")
    tabs = client.get_tabs(client.logged_in_as)
    for tab in tabs:
        albums = client.get_albums_in_tab(tab.id)
        for album in albums:
            print(album.name)
```

### ZIP album downloader

```python
import asyncio

from httpx import AsyncClient

from zoneramaapi import download_album

client = AsyncClient()
asyncio.run(download_album(client, 42))
```
